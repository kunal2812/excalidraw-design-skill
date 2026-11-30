# Excalidraw Design Skill

Create and revise editable Excalidraw diagrams for engineering specs and technical design documents. The skill covers architecture, sequence, decision flow, state machine, and entity relationship diagrams.

The installed folder contains all instructions, references, and native starters needed to create or edit `.excalidraw` files. The skill needs no third-party downloads, scripts, or other skills. Use an already available local Excalidraw editor or renderer for optional PNG previews.

| Demo | Editable scene | 2× PNG |
| --- | --- | --- |
| Architecture | [Scene](.agents/skills/excalidraw-design-skill/assets/architecture-starter.excalidraw) | [Preview](examples/architecture-starter.png) |
| Sequence | [Scene](.agents/skills/excalidraw-design-skill/assets/sequence-starter.excalidraw) | [Preview](examples/sequence-starter.png) |
| Decision flow | [Scene](examples/decision-demo.excalidraw) | [Preview](examples/decision-demo.png) |

## Install

Extract the ZIP or copy the full `excalidraw-design-skill` folder from `.agents/skills/` in the source checkout. Place it under the project destination in the table. For example, Codex should find `.agents/skills/excalidraw-design-skill/SKILL.md` in the project. Keep one copy per project. For clients that accept a ZIP upload, use the original ZIP.

| Client | Project destination or upload | Check discovery |
| --- | --- | --- |
| Codex | `.agents/skills/` | `/skills` or `$excalidraw-design-skill` |
| Claude Code | `.claude/skills/` | `/excalidraw-design-skill` |
| Claude.ai and Cowork | Upload `excalidraw-design-skill.zip` under **Customize → Skills** with file creation enabled | Enable the skill and request it by name |
| Google Antigravity App, CLI, IDE | `.agents/skills/` | Use `/excalidraw-design-skill` in the App or CLI, or check IDE Customizations |
| GitHub Copilot CLI | `.agents/skills/` | `/skills get excalidraw-design-skill` |
| VS Code with GitHub Copilot | `.github/skills/` | Check the chat slash-command picker for `/excalidraw-design-skill` |
| Cursor | `.agents/skills/` | Check the `/` picker or **Customize → Skills** |
| Gemini CLI | `.agents/skills/` | `/skills list` |
| OpenCode | `.agents/skills/` | Reference `@excalidraw-design-skill` or ask for the skill by name |
| Devin Local | `.agents/skills/` | Check **Customize → Skills** or use `/excalidraw-design-skill`. The older Windsurf directory is `.windsurf/skills/`. |
| Cline | `.cline/skills/` | Check the Skills tab or use `/excalidraw-design-skill` |
| Kiro | `.kiro/skills/` | Check **Agent Steering & Skills** or use `/excalidraw-design-skill` |

For another Agent Skills client, use its skill directory or archive upload. Keep `SKILL.md`, `assets/`, and `references/` together.

To update a folder-based install, remove the previous skill folder, install the full new folder, and start a fresh agent session. To uninstall, remove the installed folder. For Claude's ZIP install, remove the upload in **Customize → Skills** and add the new ZIP when updating.

## Try it

> Use the `excalidraw-design-skill` skill to draw an editable sequence diagram. The client sends `POST /orders` and the Order API checks for a duplicate `requestId`. The database returns an existing order or stores a new one, then the API replies to the client. Keep the duplicate and new-order paths separate. Save the `.excalidraw` file and export a white-background PNG preview if a renderer is available.

Check that the output exists with the `.excalidraw` extension. Open it as text to confirm `"type": "excalidraw"` and an `elements` array containing the requested nodes and relationships. Record editor and visual checks separately using the [evaluation protocol](docs/evaluation.md).

## Build and report issues

Run `python scripts/package_skill.py` from the checkout with Python 3.12. The builder uses only the Python standard library. It validates the manifest, linked resources, and editable starter scenes, then writes `excalidraw-design-skill.zip` and its SHA-256 file to `dist/`.

Use the repository's Issues tab to report a failure. Include the client and version, operating system, skill ZIP checksum, and a synthetic prompt that reproduces the issue. Share scene files only when they contain material you can disclose.
