# Data Model: Map Documents in a Real Workspace of the Solution IDE Concept

What this feature keeps, where, and what holds it together. The shapes of the files, field by field, are in [contracts/map-documents.md](contracts/map-documents.md); this page says what the things are and how they relate.

## What is kept, and where

| Thing | Where it is kept | Who writes it |
| --- | --- | --- |
| The entry of a map document: its id, file, name and kind, and its icon where it has its own | One line of the `.adp` of its level, as `project-format.md` has it. Unchanged by this feature (FR-015) | The commands of the hierarchy: add, rename, move, delete |
| A mind map | Its own file, `<name>.mm` | The mind map's tool |
| A Wardley map | Its own file, `<name>.owm` | The Wardley map's tool |
| A map view | Its own file, `<name>.gmap` | The map view's tool |
| GeoJSON data | Its own file, `<name>.geojson` | The GeoJSON tool |
| Which element of a document is marked, how far a map is zoomed while it is open | Nowhere: it is of the window, as in the showcase | Nobody |

Nothing of a document is kept in an `.adp`, in a `.user.adp` or in the folders the system has for a person's own (FR-004).

## The documents

- **Mind map**: a central topic, and under it branches, each with a text, an optional note, an optional link to an item of the project, and branches of its own. An element is named by its place: the places of the branches from the central topic down.
- **Wardley map**: components, each with a name, how visible it is to the user and how evolved it is, both from 0 to 1, optionally that it is the user, where it is evolving to, and a link to an item; and needs, each a pair of the places of two components.
- **Map view**: layers in the order they are drawn, each with a name, a colour, optionally the GeoJSON data it draws, a filter, whether it is hidden and whether its features show their names; and optionally the middle of the map, how close it is, and whether it shows as a map or as a table.
- **GeoJSON data**: a collection of features, each with an id, a geometry that is a point, a line or an area, and properties, of which `name` is what the feature is called.

## How they relate

- A **layer** of a map view names its **GeoJSON data** by the id of that item, which is the id the `.adp` of the data's level gives it. The id does not change when the data is renamed or moved, so the map keeps its data. A layer whose data is gone, or cannot be read, draws nothing, and the data's own file is the error.
- A **branch** of a mind map and a **component** of a Wardley map may link to an item of the project, by its id, the same way.
- A map document is an **element** of its level like any other document: it is added, renamed, moved and deleted by the commands of spec 096, which change its file and the `.adp` together.

## The states of a document's file

| State of the file | What the tool shows | What can be done |
| --- | --- | --- |
| Holds a document its tool reads | The document | Every change the showcase offers; each is written to the file |
| Changed by somebody else since it was read | The document as it was read, then as it is now | A write on the older one is refused, nothing is lost, and the document is read again |
| Empty, not JSON, or not the shape its tool reads | That it cannot read the file; no document | Nothing in the tool. The Problems name the file and open it as text |
| Holds conflict markers | As the row above | The conflict is resolved as spec 096 resolves one |
| Read-only on disk | The document | Nothing: the tool is locked, with the reason |
| Under a link | The document | Nothing: what a link brings is read-only (spec 096 FR-040) |
| Gone, while the `.adp` names it | Nothing | The error spec 096 gives a missing file |

## What a write is

A change in a tool is one write of the whole document to its file, over the version of the file the document was read as. It is one command in the history of the person who made it. The file after the write is the document laid out as the contract says, so two files that hold the same document are the same bytes.
