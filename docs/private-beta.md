# Excalidraw Design Skill private beta

Use the same approved `excalidraw-design-skill.zip` for all five testers. Ask each tester to use a supported client, a local Excalidraw editor, and a fresh workspace with the skill absent. The maintainer supplies the ZIP and its SHA-256. Check that the ZIP matches before starting. On Windows, use `Get-FileHash .\excalidraw-design-skill.zip -Algorithm SHA256`. On macOS, use `shasum -a 256 excalidraw-design-skill.zip`. On Linux, use `sha256sum excalidraw-design-skill.zip`.

## Run the test

1. Start a stopwatch at `0` seconds when you open the [installation guide](../README.md#install). Install the skill and invoke it with the prompt below. Use the guide without maintainer help. If you need help, record the elapsed seconds and the blocked step before getting assistance.
2. Open the returned `.excalidraw` file in your local editor. Record the elapsed whole seconds at the first successful open. Check all three relationships against the prompt.
3. Rename `PlanCreated` to `PlanSaved` in the editor. Save the file and reopen it. Record the elapsed whole seconds once you confirm the saved change and the other labels and connector directions. Record any optional PNG export separately.

> Use `excalidraw-design-skill` to draw an editable architecture diagram. `Meal Gateway` sends `Create plan` to `Plan Service`. `Plan Service` saves the plan to `Plan Store` and publishes `PlanCreated` to `Plan Events`. Save the result as a native `.excalidraw` file.

## Record the results

Use a pseudonymous tester ID. Save shareable diagrams or screenshots separately from the result sheet. At a seven-day check-in, record whether the tester actually used the skill for another diagram. Use `Yes`, `No`, or `No response` for that check-in.

| Field | Result |
| --- | --- |
| Tester ID | |
| Client and version, operating system, ZIP SHA-256 | |
| Installed and invoked the skill without assistance | |
| Native file opened, with all three relationships verified | |
| Renamed label persisted after saving and reopening | |
| Start, first open, and verified edit or stop (elapsed seconds) | |
| Optional PNG result | |
| Failed step, defect, or manual correction | |
| Actual use for another diagram at seven days | |

| Tester | Client and OS | First open (s) | Verified edit or stop (s) | Outcome | Blocker | Used again at seven days |
| --- | --- | --- | --- | --- | --- | --- |
| B01 | | | | Pending | | |
| B02 | | | | Pending | | |
| B03 | | | | Pending | | |
| B04 | | | | Pending | | |
| B05 | | | | Pending | | |

Mark an outcome `Pass` when the tester independently installs and invokes the approved build, opens a native file with all three relationships, and verifies the saved edit after reopening. Record other outcomes as `Assisted`, `Blocked`, or `Pending`.

The beta passes when five runs are recorded and at least four are `Pass`. Before launch, resolve reproducible blockers in installation, scene integrity, source fidelity, or legibility. Report the count out of five, the ZIP SHA-256, the median time to first open among passing runs, the blockers, and how many testers used it again out of those who responded at seven days.
