# Rendering and verification

## Prepare the native file

Use the bundled [architecture starter](../assets/architecture-starter.excalidraw) for native shapes, bound node labels, and attached arrows. Use the [sequence starter](../assets/sequence-starter.excalidraw) for lifelines, horizontal message arrows, and standalone labels. Copy a native element of the same type as a starting point, give it a unique ID, and update its geometry and style. Keep `text` and `originalText` in sync when changing a label. Linear element coordinates in `points` are relative to the element's `x` and `y`.

A new scene is a UTF-8 JSON object with `type: "excalidraw"`, `version: 2`, `source: "excalidraw-design-skill"`, an `elements` array, `appState`, and a `files` map. Use an empty `files` map for a diagram without embedded files. Preserve the original schema and file map for existing scenes. When available offline, a local Excalidraw editor can save the native file directly. An installed SDK exposing `convertToExcalidrawElements` can turn simplified shapes, labels, and endpoint declarations into full elements. Set `regenerateIds: false` when preserving supplied IDs.

Check unique IDs and finite geometry, including every coordinate in a linear element's points. Check that text with a `containerId` appears as `type: "text"` in that container's `boundElements`. For each non-null arrow binding, the target must exist and list that arrow in its own `boundElements`. Also verify the reverse: each `boundElements` entry names an element that points back. For scenes with frames or images, check frame IDs and file references. Use the editor's import or the SDK's restore path when available to check that the scene opens and labels and bindings survive. A JSON check alone cannot verify appearance.

Keep external references inert when opening or rendering imported scenes. If the editor would load remote content automatically, disable those references in a temporary copy before previewing. Retain them in the saved scene as appropriate and report any content excluded from the preview.

## Export an opaque white PNG at 2x

Use an already-available local renderer that can run offline. Apply white and 2x settings to the export, leaving the native document's appearance settings intact. Keep enough padding for strokes and labels. Leave embedded scene data off unless requested.

Choose the API supplied by the installed version:

- With `exportScene`, pass `type: "png"`, `data: { elements, appState, files }`, and `config: { canvasBackgroundColor: "#ffffff", theme: "light", scale: 2, padding: 24, embedScene: false }`.
- With the older `exportToBlob` API, pass `mimeType: "image/png"`, `exportPadding: 24`, and export app state with `exportBackground: true`, `viewBackgroundColor: "#ffffff"`, `exportWithDarkMode: false`, and `exportEmbedScene: false`. For the API that uses `getDimensions`, use `(width, height) => ({ width: 2 * width, height: 2 * height, scale: 2 })` without a simultaneous size cap. Use the same scene data and `files` map.

Decode the written PNG. Check it has a white opaque background and the expected 2x pixel dimensions for the same content and padding, allowing renderer rounding. Inspect it at the intended document width for legibility, missing glyphs, clipped shapes or arrowheads, and overlaps. Trace each connector from end to end using the [routing rules](engineering-style.md#compose-the-view). Check that each label belongs to one clear path. If the editor can import the scene but cannot export, report those outcomes separately. If it cannot open the scene or no renderer is usable, keep the verified `.excalidraw` file, report what was checked, and mark the preview unavailable. Leave any stale PNG out of the deliverable list.

For a PNG intended for embedding, provide short alt text describing its purpose and key takeaway. For complex logic, add a nearby text summary of the important paths, conditions, or relationships. Include this text in the delivery message when there is no destination document to edit.

For manual export, open the saved file in a local Excalidraw editor, clear the selection, and open the image export dialog. Choose PNG, enable a white background, select light rendering and 2x scale, then save the image beside the scene. If the scene's background must be changed to white to do this, use a temporary copy.

Use the bundled scene examples and the tooling already available locally. Keep source material and scene data local by default.
