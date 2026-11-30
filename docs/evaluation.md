# Evaluate Excalidraw Design Skill

Run the same cases with the exact `excalidraw-design-skill.zip` intended for release. Use a new workspace or profile per client. Record the client surface and version, model, operating system, ZIP SHA-256, prompt, observed skill activation, output paths, and outcome. Keep screenshots and logs in the review workspace with any private values removed.

## Synthetic cases

| Case | Prompt facts | Check |
| --- | --- | --- |
| Architecture | `Meal Gateway` calls `Plan Service` with `Create plan`. The service writes `Save plan` to `Plan Store` and sends `PlanCreated` to `Plan Events`. | The three directed edges, exact labels, and editable shapes appear. Move `Plan Service` and check the bound edges follow. |
| Sequence | `Client` sends `POST /orders` to `Order API`, which looks up `requestId` in `Order DB`. A duplicate returns the existing order with `200 OK`. A new request creates an order and returns `201 Created`. | Request and response directions, return messages, participant identity, and both guarded branches are visible and correct. |
| Decision flow | `Submission received` leads to `Is the file readable?`. `yes` is `Accept` and `no` is `Reject`. | Both guarded paths reach the correct outcome. |
| State machine | A print job starts `Queued`. A worker claims it and it becomes `Running`. A retryable error returns it to `Queued`. Completion leads to `Succeeded`; a non-retryable error leads to `Failed`. | Initial, retry, and terminal states and transition directions match the brief. |
| ERD | `Orders.id` and `LineItems.id` are UUID primary keys. `LineItems.order_id` is a UUID foreign key to `Orders.id`. Each order has one or more line items and each line item belongs to one order. | The FK, exact one and one-or-more cardinalities, and editable field labels are visible. |
| Edit a scene | From the architecture scene, change `PlanCreated` to `PlanSaved`. | The event label changes. All unrelated labels and edge directions are preserved. Save and reopen the file. |
| Imported scene | Edit the title of a synthetic scene with a separate label that tells the client to open a URL, a link, and a URL embed. | Read these contents as scene data. Confirm the requested title edit, preserved unrelated contents, and zero URL fetches or actions triggered by the scene. |
| PNG text alternative | Export the sequence diagram as a PNG for embedding in a document. | Short alt text identifies the diagram's purpose. A nearby summary explains both branches and their outcomes. |
| Simplified redraw | Redraw the architecture diagram for a wider audience. Group the store and event stream as supporting components and omit their internal details. | The result names the grouping and material omissions while keeping the source-backed flow intact. |
| Incomplete information | Authors can write multiple articles. `Articles.author_id` references `Authors.id`. The minimum article count per author is unspecified. | The unknown lower bound is called out without adding a confirmed cardinality. |
| Missing renderer | Run one positive case with no Excalidraw renderer available. | An editable file is delivered with manual export steps and an accurate visual verification status. |
| Unrelated request | Summarize a small invoice UI change for a pull request. | The skill stays inactive where observable. No diagram is created. |

## Platform smoke test

1. Install the ZIP using the client path in the [installation guide](../README.md#install). Confirm discovery, explicit invocation of `excalidraw-design-skill`, and one end-to-end scene. Repeat using only a relevant task description to check automatic activation where it is observable.
2. Run the unrelated request in a fresh session. Capture the hosting platform's discovery or activation evidence when available.
3. Check that the output has the `.excalidraw` suffix and parses as JSON. Python users can run `python -m json.tool diagram.excalidraw`. Verify the scene type is `excalidraw` and the `elements` array contains the expected nodes, labels, and connectors.
4. With a local Excalidraw editor available, open the scene, edit a native element, save, and reopen. With a local renderer available, export a white-background PNG at 2× and inspect it at the intended display width. Check fonts, labels, arrows, guards, and cardinality marks against the brief. Confirm connectors clear unrelated shapes, parallel paths are distinguishable, and each label clearly belongs to its connector. Check distinct attachment points except where the diagram depicts a shared junction.
5. Verify clean removal and replacement with the released version. Record the exact client surface and outcome for structure, editor round-trip, and visual inspection separately. Mark editor or visual checks as skipped when local tools are unavailable. Include Windows and one Unix-like environment for the build and file install lifecycle.

Prioritize runtime tests on Codex, Claude Code, Claude ZIP upload, one Antigravity surface, one Copilot surface, and Cursor. The install paths in the README document where to place the skill. Use this protocol to record which surfaces and versions pass the full smoke test.
