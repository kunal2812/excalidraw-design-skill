# Engineering diagram style

## Compose the view

- Give the diagram a task-level title. If it shows only one deployment, phase, or request path, put that scope in the caption or title. Keep exact identifiers, event names, and conditions when readers need to match them to the source.
- Start with dark ink on white and use a built-in handwritten font for headings and prose labels. Start around 30–34 px for titles, 19–22 px for node labels, and 15–17 px for edge labels. Adjust for the document's actual display size. A built-in monospace face works for schema fields that need alignment.
- Use gently rough outlines, a small set of muted fills, and consistent stroke widths. Pick colors by role within a diagram and keep the roles readable through names, shapes, or line styles too. For example, light blue can mark internal components and light mint can mark persistence, with the role explicit in each label.
- Leave a gutter between nodes and clear space above or beside each connector for its label. Prefer direct horizontal or vertical routes. Split dense views by system boundary or scenario when one view would hide the reading order. A legend earns its space when it decodes a repeated convention.
- Route connectors around shapes they do not attach to. Give parallel connectors separate lanes. Give each connector a distinct attachment point unless the diagram represents a shared junction. Keep each label close to its own connector and clear of other lines, lifelines, and labels.

## Match the diagram to the question

| View | Draw | Compare with the source |
| --- | --- | --- |
| Architecture | Place interacting components along a consistent reading axis. Draw and label meaningful ownership, trust, or deployment boundaries. Label edges with an operation, data flow, or dependency. Keep connectors directed according to the relationship being shown. | Component names and roles, boundary membership, connector direction, protocols and sync/async behavior where stated. |
| Sequence | Position participants in columns with dashed lifelines. Put calls, replies, and events on separate rows in chronological order. Mark alternatives, parallel regions, loops, or timeouts when they change the interpretation. A dashed reply style is useful when the distinction is explained. | Sender, receiver, exact message names, return direction, ordering, branching, and synchronous versus asynchronous behavior. |
| Decision flow | Use a start marker, actions, decision diamonds, and explicit terminal outcomes. Put a condition on each outgoing decision edge and show the re-entry point for loops. | Every in-scope path, guard, fall-through, error exit, and retry limit supported by the source. |
| State machine | Use a named initial marker and state nodes. Label transitions as `event [guard] / action` when those parts exist. Show terminal states, self-loops, and cancellation where applicable. | Initial state, exact state names, transition source and target, guards, actions, and any invalid transitions explicitly called out. |
| Entity relationship | Make each entity a card with a name and the relevant fields. Mark primary and foreign keys. Put minimum and maximum cardinality at the matching endpoints, using text such as `0..1` and `1..*` or a clear crow's-foot convention. | Entity and field names, key ownership, optionality, multiplicity, and any join entities or uniqueness constraints in view. |

Crow's-foot arrowhead IDs vary across Excalidraw versions. Verify the symbols in the target editor or put native text such as `0..1` or `1..*` beside each endpoint when compatibility is uncertain.

When source evidence conflicts or is incomplete, retain the stated facts and mark the specific gap in the diagram or its accompanying note. Visual shorthand should never introduce an undocumented default, edge, guarantee, or relationship.
