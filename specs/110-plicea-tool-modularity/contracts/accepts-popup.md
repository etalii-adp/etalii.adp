# Contract: Changing What a Container Accepts

The context-menu entry, its popup and the one storage call they use (FR-013 to FR-019).

## The entry

- Shown in the context menu of an item that is a level (an item with `children`), in the Explorer and on a canvas, as **Accepted tools…**, after the entries for icon and colour.
- Disabled, with the reason as its tooltip, where the level is read-only, locked or read through a link, using the reasons `lockedWhy`, `readOnlyBy` and `unwritable` give today.

## The popup

- A list of the kinds of the catalogue grouped by the catalogue's areas, each with its icon, its label and a check box; the kinds the level accepts are checked. System tools with rules of their own are not listed (FR-019).
- A filter field at the top, as other pickers of the page have.
- Changing a check box sends the whole new list at once; the popup stays open and shows the result.
- Unchecking a kind of which the level holds items shows, under the list, "<n> <kind> stay here; new ones can no longer be added" (FR-017).
- Keyboard: arrows move, Space toggles, Escape closes.

## The storage call

```proto
// solution.proto
rpc SetAccepts(SetAcceptsRequest) returns (Done);
message SetAcceptsRequest {
  ProjectRef project = 1;
  string id = 2;                  // the level
  repeated string accepts = 3;    // kind names, in catalogue order
}
```

- Implemented by the program's solution store as `SetIcon` is: it writes `accepts` of the level's settings file, refuses a level that cannot be written with the reason the others give, and records one step of the hierarchy's undo.
- A collaboration shares it as any change of a level (spec 102).
- The showcase's worker serves it as the program does (spec 109's one server).
- After it, `placedIn` and the Toolbox, the canvas's offers and the Explorer's "New" read the new list at once.
