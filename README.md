# Excalidraw Design Skill

Turn engineering notes into editable Excalidraw diagrams. Use the skill to create a new diagram or revise an existing one while preserving its technical meaning.

[Try the before-and-after demo](#revise-a-crowded-diagram) · [See live examples](#live-examples) · [Install the skill](#install)

## Revise a crowded diagram

This synthetic glossary pipeline starts with tight spacing and labels that overlap arrows and boxes. The revision separates the paths and keeps the same components, labels, directions, bindings, and publishing boundary.

| Before | After |
| --- | --- |
| [![Crowded glossary architecture with labels overlapping arrows and boxes](examples/architecture-revision/architecture-before.png)](examples/architecture-revision/architecture-before.png) | [![The same glossary architecture with distinct connector routes and readable labels](examples/architecture-revision/architecture-after.png)](examples/architecture-revision/architecture-after.png) |
| [Editable input](examples/architecture-revision/architecture-before.excalidraw) | [Editable result](examples/architecture-revision/architecture-after.excalidraw) |

[Watch the walkthrough](examples/architecture-revision/demo.mp4) · [Read the walkthrough transcript](examples/architecture-revision/transcript.md)

> Use excalidraw-design-skill to revise architecture-before.excalidraw. Keep every component, label, arrow direction, binding, and workspace boundary. Put Snapshot builder and Snapshot store inside Publishing workspace. Keep Glossary maintainer and Lookup reader outside it. Straighten and separate the connectors and labels so the flow is readable at document width. Save a new editable architecture-after.excalidraw and export a white 2x PNG when a local renderer is available.

## Live examples

Expand an example for the prompt and its rendered result. Open the editable scene in a local Excalidraw editor to change labels, nodes, and connections.

To switch between examples, copy prompts, and open scene files in one view, open [`examples/index.html`](examples/index.html) in a browser from a cloned or downloaded checkout. The gallery runs offline.

| Example | What it shows | Editable scene |
| --- | --- | --- |
| Architecture | The publishing boundary around a glossary snapshot pipeline | [`.excalidraw`](.agents/skills/excalidraw-design-skill/assets/architecture-starter.excalidraw) |
| Sequence | A planner looks up available rooms for a time window | [`.excalidraw`](.agents/skills/excalidraw-design-skill/assets/sequence-starter.excalidraw) |
| Decision flow | A collection rename either saves or returns a name conflict | [`.excalidraw`](examples/decision-demo.excalidraw) |
| State machine | A print job retries, succeeds, or fails | [`.excalidraw`](examples/state-machine.excalidraw) |
| ERD | A meal belongs to one plan, and a plan has one or more meals | [`.excalidraw`](examples/erd.excalidraw) |

<details>
<summary>Architecture · Glossary snapshot build</summary>

> Use `excalidraw-design-skill` to draw an editable architecture diagram. The Glossary maintainer starts a build. The Snapshot builder writes the snapshot to the Snapshot store. The Lookup reader reads the snapshot. Put the builder and store inside the Publishing workspace, and keep the maintainer and reader outside it.

![Glossary snapshot architecture showing build, write, and read paths across the publishing workspace boundary](examples/architecture-starter.png)

</details>

<details>
<summary>Sequence · Room availability lookup</summary>

> Use `excalidraw-design-skill` to draw an editable sequence diagram. The Planner asks the Room index to find rooms for a time window. The Room index gets opening hours from the Hours catalog. The catalog returns the hours, and the index replies to the Planner with available rooms.

![Room availability sequence with the Planner, Room index, and Hours catalog showing the request and reply order](examples/sequence-starter.png)

</details>

<details>
<summary>Decision flow · Rename a collection</summary>

> Use `excalidraw-design-skill` to draw an editable decision flow. When a rename is requested, check whether the proposed name is already in use in the workspace. Return a name conflict if it is, or save the new name if it is free.

![Rename decision flow with a yes branch that returns a name conflict and a no branch that saves the new name](examples/decision-demo.png)

</details>

<details>
<summary>State machine · Print job lifecycle</summary>

> Use `excalidraw-design-skill` to draw an editable print-job state machine. Start in Queued, move to Running when a worker claims the job, return to Queued on retryable errors, and end in Succeeded when printing finishes or Failed on a non-retryable error.

![Print job states with a retry path from Running to Queued and separate transitions to Succeeded and Failed](examples/state-machine.png)

</details>

<details>
<summary>ERD · Meal plans</summary>

> Use `excalidraw-design-skill` to draw an editable ERD for Plans and Meals. `Plans.id` and `Meals.id` are UUID primary keys. `Meals.plan_id` is the UUID foreign key to `Plans.id`. Each Meal has one Plan, and a Plan has one or more Meals.

![ERD of Plans and Meals showing their UUID primary keys, the Meals.plan_id foreign key, and one-to-many cardinality](examples/erd.png)

</details>

## Install

1. Download `excalidraw-design-skill.zip` from the GitHub Releases tab and extract it, or copy the full `excalidraw-design-skill` folder from `.agents/skills/` in the checkout.
2. Place it in the project directory for your client. Codex, for example, discovers `.agents/skills/excalidraw-design-skill/SKILL.md`.
3. Start a new agent session and paste one of the example prompts above. Open the generated `.excalidraw` file to check that the labels and connectors are editable.

The skill folder includes the instructions, references, and native starters. Use an available local Excalidraw editor or renderer for optional PNG output.

If GitHub CLI is already installed, Codex users can install from a local checkout with one command. Run it from the target project and replace the example path with the checkout path.

```sh
gh skill install "/absolute/path/excalidraw-design-skill" excalidraw-design-skill --from-local --allow-hidden-dirs --agent codex --scope project
```

<details>
<summary>Install paths and invocation by client</summary>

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

</details>

For another Agent Skills client, use its skill directory or archive upload. Keep `SKILL.md`, `assets/`, and `references/` together.

To update a folder-based install, remove the previous skill folder, install the full new folder, and start a fresh agent session. To uninstall, remove the installed folder. For Claude's ZIP install, remove the upload in **Customize → Skills** and add the new ZIP when updating.

## Build and report issues

Run `python scripts/package_skill.py` from the checkout with Python 3.12. The builder uses only the Python standard library. It validates the manifest, linked resources, and editable starter scenes, then writes `excalidraw-design-skill.zip` and its SHA-256 file to `dist/`.

Use the [evaluation protocol](docs/evaluation.md) to distinguish a file validation, editor round-trip, and visual check. File issues with your client and version, operating system, ZIP checksum, and a synthetic prompt that reproduces the problem. Share scene files only when they contain material you can disclose.

## License

[MIT](LICENSE)
