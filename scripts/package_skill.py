"""Validate the skill and build a deterministic, single-folder distribution ZIP."""

import argparse
from hashlib import sha256
from io import BytesIO
import json
from math import isfinite
from pathlib import Path, PurePosixPath
import posixpath
import re
from urllib.parse import unquote, urlsplit
from zipfile import ZIP_STORED, ZipFile, ZipInfo


SKILL_NAME = "excalidraw-design-skill"
SKILL_DIR = Path(__file__).resolve().parents[1] / ".agents" / "skills" / SKILL_NAME
REQUIRED_FILES = {
    "SKILL.md",
    "agents/openai.yaml",
    "assets/architecture-starter.excalidraw",
    "assets/sequence-starter.excalidraw",
    "references/engineering-style.md",
    "references/rendering.md",
}
OPTIONAL_FILES = {"LICENSE", "LICENSE.md", "LICENSE.txt", "NOTICE", "NOTICE.md", "NOTICE.txt"}
SCALAR_KEYS = {"name", "description", "license", "compatibility", "allowed-tools"}
EXTERNAL_SOURCE = re.compile(rb"(?:https?|ftps?|ssh|git)://|git@[^\s:]+:|(?<!:)//[a-z0-9-]+(?:\.[a-z0-9-]+)+", re.I)


def check(condition, message):
    if not condition:
        raise ValueError(message)


def validate_manifest(markdown, skill_name):
    # This package uses plain strings on single lines. Keep this check scoped to
    # the committed frontmatter format instead of trying to parse generic YAML.
    match = re.fullmatch(r"---\n(.+?)\n---\n(.*)", markdown, re.S)
    check(match and match[2].strip(), "SKILL.md needs frontmatter followed by instructions")
    fields = {}
    for line in match[1].splitlines():
        key, separator, value = line.partition(": ")
        check(separator and key in SCALAR_KEYS and key not in fields,
              f"SKILL.md expected a unique scalar field, got {line!r}")
        check(value.strip() and value == value.strip()
              and not re.search(r"^[-?:] |^[\[\]{},&*!|>'\"%@`#]|:\s|\s#|:$", value),
              f"SKILL.md {key} must be a plain single-line YAML string")
        check(not re.fullmatch(r"(?:null|true|false|yes|no|on|off|~|[-+]?\d[\d._+-]*)", value, re.I),
              f"SKILL.md {key} must be a string")
        fields[key] = value
    check(fields.get("name") == skill_name and len(skill_name) <= 64
          and re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", skill_name),
          "SKILL.md name must match the skill folder and use lowercase kebab case")
    check(0 < len(fields.get("description", "")) <= 1024,
          "SKILL.md needs a description of 1–1024 characters")
    check(len(fields.get("compatibility", "")) <= 500, "SKILL.md compatibility exceeds 500 characters")


def validate_openai_metadata(contents, skill_name):
    lines = contents.decode("utf-8").splitlines()
    keys = {"display_name", "short_description", "default_prompt"}
    check(len(lines) == len(keys) + 1 and lines[0] == "interface:",
          "agents/openai.yaml needs interface metadata")
    interface = {}
    for entry in lines[1:]:
        match = re.fullmatch(r"  ([a-z_]+): (\".*\")", entry)
        check(match and match[1] in keys and match[1] not in interface,
              f"agents/openai.yaml expected a unique quoted interface field, got {entry!r}")
        interface[match[1]] = json.loads(match[2])
    prompt_skill = re.search(rf"\${re.escape(skill_name)}(?![a-z0-9-])", interface["default_prompt"])
    check(interface["display_name"].strip() and 25 <= len(interface["short_description"]) <= 64
          and prompt_skill, "agents/openai.yaml interface metadata is invalid")


def validate_links(filename, markdown, files):
    for target in re.findall(r"\]\(([^)]+)\)", markdown):
        link = urlsplit(target)
        if target.startswith("#"):
            continue
        path = unquote(link.path)
        relative = posixpath.normpath(posixpath.join(PurePosixPath(filename).parent.as_posix(), path))
        check(not link.scheme and not link.netloc and not path.startswith("/") and relative in files,
              f"{filename} links to a missing or nonportable resource: {target}")


def validate_scene(filename, contents):
    try:
        scene = json.loads(contents)
        check(scene["type"] == "excalidraw" and scene["version"] == 2 and isinstance(scene["files"], dict),
              "expected an Excalidraw version 2 scene")
        elements = scene["elements"]
        by_id = {element["id"]: element for element in elements}
        check(by_id and len(by_id) == len(elements), "scene is empty or has duplicate element IDs")
        for element_id, element in by_id.items():
            check(isinstance(element_id, str) and element_id, "expected a nonempty string element ID")
            geometry = [element[key] for key in ("x", "y", "width", "height")]
            geometry.extend(coordinate for point in element.get("points", []) for coordinate in point)
            check(all(type(value) in (int, float) and isfinite(value) for value in geometry),
                  f"{element_id}: geometry must be finite")
            bindings = element.get("boundElements") or []
            for binding in bindings:
                child = by_id[binding["id"]]
                if binding["type"] == "text":
                    backlink = child.get("containerId") == element_id
                else:
                    backlink = any((child.get(key) or {}).get("elementId") == element_id
                                   for key in ("startBinding", "endBinding"))
                check(backlink and binding["type"] == child["type"], f"{element_id}: broken child binding")
            for key in ("startBinding", "endBinding", "containerId"):
                reference = element.get(key)
                if reference:
                    target_id = reference if key == "containerId" else reference["elementId"]
                    target = by_id[target_id]
                    check({"id": element_id, "type": element["type"]} in (target.get("boundElements") or []),
                          f"{element_id}: {key} has no reciprocal binding")
            if element["type"] == "image":
                check(element.get("fileId") in scene["files"], f"{element_id}: missing image data")
            if element.get("frameId"):
                check(element["frameId"] in by_id, f"{element_id}: missing frame")
    except (ValueError, KeyError, TypeError, AttributeError, OverflowError) as error:
        raise ValueError(f"{filename}: {error}") from error


def normalize(contents):
    return contents.replace(b"\r\n", b"\n")


def load_files(skill_dir):
    entries = list(skill_dir.rglob("*"))
    check(not skill_dir.is_symlink() and not any(path.is_symlink() for path in entries),
          "The skill directory must contain ordinary files, not symlinks")
    paths = {path.relative_to(skill_dir).as_posix(): path for path in entries if path.is_file()}
    missing = REQUIRED_FILES - paths.keys()
    unexpected = paths.keys() - REQUIRED_FILES - OPTIONAL_FILES
    check(not missing, f"Missing required skill files: {', '.join(sorted(missing))}")
    check(not unexpected, f"Files outside the package allowlist: {', '.join(sorted(unexpected))}")
    files = {name: normalize(path.read_bytes()) for name, path in paths.items()}
    validate_manifest(files["SKILL.md"].decode("utf-8"), skill_dir.name)
    validate_openai_metadata(files["agents/openai.yaml"], skill_dir.name)
    for name, contents in files.items():
        check(not EXTERNAL_SOURCE.search(contents), f"{name} refers to an external source")
        if name.endswith(".md"):
            validate_links(name, contents.decode("utf-8"), files)
        if name.endswith(".excalidraw"):
            validate_scene(name, contents)
    return files


def build_zip(files, skill_name):
    buffer = BytesIO()
    with ZipFile(buffer, "w", ZIP_STORED) as archive:
        for name in sorted(files):
            entry = ZipInfo(f"{skill_name}/{name}", (1980, 1, 1, 0, 0, 0))
            entry.create_system = 3
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, normalize(files[name]))
    return buffer.getvalue()


def verify_zip(data, files, skill_name):
    with ZipFile(BytesIO(data)) as archive:
        expected = {f"{skill_name}/{name}": contents for name, contents in files.items()}
        check(archive.namelist() == sorted(expected) and archive.testzip() is None,
              "ZIP entries or integrity check failed")
        check(all(archive.read(name) == contents for name, contents in expected.items()),
              "ZIP members differ from the validated sources")
    windows_style = {name: files[name].replace(b"\n", b"\r\n") for name in reversed(files)}
    check(data == build_zip(windows_style, skill_name), "ZIP changes with CRLF or source file order")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(f"dist/{SKILL_NAME}.zip"),
                        help="destination ZIP path (default: %(default)s)")
    output = parser.parse_args().output.resolve()
    try:
        check(not output.is_relative_to(SKILL_DIR.resolve()), "Write the ZIP outside the skill directory")
        files = load_files(SKILL_DIR)
        data = build_zip(files, SKILL_NAME)
        verify_zip(data, files, SKILL_NAME)
        output.parent.mkdir(parents=True, exist_ok=True)
        output.write_bytes(data)
        digest = sha256(data).hexdigest()
        output.with_name(f"{output.name}.sha256").write_bytes(f"{digest}  {output.name}\n".encode("utf-8"))
    except (OSError, ValueError) as error:
        parser.exit(1, f"Package validation failed: {error}\n")
    print(f"Validated {len(files)} files and built {output}\nSHA-256 {digest}")


if __name__ == "__main__":
    main()
