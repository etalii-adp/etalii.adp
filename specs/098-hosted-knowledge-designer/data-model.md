# Data Model: The Knowledge Designer of the Solution IDE Concept, Kept in Its `.adp` File

What this feature keeps, where, and what holds it together. The form of the file, key by key, is in [contracts/table-file.md](contracts/table-file.md); this page says what the things are and how they relate.

## What is kept, and where

| Thing | Where it is kept | Who writes it |
| --- | --- | --- |
| The entry of a table: its id and the name of its file | One line of the `.adp` of its level, `{ id, file: <name>.adp }` | The commands of the hierarchy: add, move, delete, and rename for the file's name |
| What identifies a table: its id, name, kind and icon | The first lines of its own file | The commands of the hierarchy: add, rename, icon |
| Its properties with their options, its views and its rows with their values | One line each of its own file | The table tool |
| Which view the table was last left in | `activeView` of its own file, as the definition has it | The table tool |
| A search that is typed, the cell that is edited, the rows that are selected, which editor of the bar is open, where the table is scrolled to | Nowhere: it is of the window (FR-011) | Nobody |

Nothing of a table is kept in a second file, in a `.user.adp` or in the folders the system has for a person's own (FR-001).

## The things

- **Knowledge table**: an element of a level of the kind `adp/knowledge-designer`. It has an id that no other element of the project has, a name, optionally an icon of its own, properties, views and rows. It always has one title property and at least one view.
- **Property**: a column. It has an id that is its own within the table, a name that no other property of the table has (ignoring case), and a type: text, number, checkbox, date, date and time, time, selection, multiple selection, relation, or link. One property is the title: a text whose value names a row wherever the row shows outside its table. It cannot be deleted, hidden or given another type.
- **Option**: one value of a selection or a multiple selection. It has an id that is its own within its property, a name and a colour. Cells, conditions and groups name it by its id, so renaming it changes one line.
- **Row**: an id that is its own within the table, and a cell for each property it has a value for. A cell names its property by id and holds its value under the key of its type.
- **View**: a way of showing the table that is kept with it. It has an id that is its own within the table and a name, and only what differs from the default: the columns that are hidden, wider, wrapped, in another place or have a calculation; the sorts in their order; the filter, which is conditions and groups of conditions; the property it groups by, with the order of the groups and which are hidden and folded; and the column up to which the table is frozen.
- **Relation**: a property whose cells name rows of a knowledge table of the project, by their ids. Its `target` is the id of the item that holds that table; without one it is the table itself. Its limit is one row or any number. A relation to the table itself with the limit one can be the parent relation: it says which row a row is under.
- **Link**: a property whose cells name an item of the project, by its id. It is the concept's own and stays as it is today.

## How they relate

```text
level .adp ──{ id, file }──▶ table file (<name>.adp)
                              ├─ id, name, kind, icon
                              ├─ properties ──▶ options
                              ├─ views ── name properties, options and rows by id
                              └─ rows ── cells ── name a property by id
                                           ├─ option(s): ids of options of that property
                                           ├─ rows: ids of rows of the table the property's target names
                                           └─ item: id of an item of the project
```

- Everything that names a property, an option, a view or a row names it by id. A rename changes one line.
- A relation's target and a link's item are ids of items, which do not change when an item is renamed or moved. A related row is found in the target table by its id and shown by its title.
- A row, an option or a property that is deleted leaves what names it as it is in other tables: a relation cell then shows what it names with a mark that it is not found (user story 5, scenario 5). Within its own table, deleting a property takes its cells, its columns, sorts, conditions, grouping and freeze with it, and deleting an option the values and group settings that name it, in the same step, as the definition says.

## Rules that hold a table together

| Rule | Where it is held |
| --- | --- |
| One title property, of type text; it is never deleted, hidden or given another type | The operations refuse it; the reader shows a table without one as the definition says |
| At least one view; the last is not deleted | The operations refuse it |
| Property names differ, ignoring case | The operations refuse a second one |
| A width is a whole number of at least 32 | The operation that sets it |
| A filter nests to three levels, counting the view's own list | The filter editor offers no deeper group |
| A row is not its own ancestor through the parent relation | The operation that sets a parent refuses it |
| A view with a sort does not let a row be dragged | The table offers no handle to drag by |
| A cell of a relation limited to one holds one row | Picking a row replaces the one it holds |

## The states of a table's file

| State | What the person sees |
| --- | --- |
| Read as a table | The table, in its tool |
| Read as a table, under a link or read-only on disk | The table, with the search, and none of the controls that change it |
| Cannot be read as a table (not YAML, an unknown key, two lines for one id, an entry of no form) | An error in the error panel; the tool says it cannot read the file and draws no table; "Open as Text" repairs it |
| Holds conflict markers | The conflict of spec 096 |
| Gone while its entry is there | The error of an entry whose file is gone |
| Changed on disk while it is open | The table read again within two seconds; a write on the older version is refused and nothing is written |

## What a command is

Every gesture is one operation on the table, one write of its file and one step of Undo (FR-030). Two gestures write two files:

| Gesture | This table | The other |
| --- | --- | --- |
| A row made from a relation cell | The cell gets the row | The table the relation names gets the row, with a new id and its title |
| Renaming, giving an icon to, moving or deleting a table | Its own file | The `.adp` of its level, or of both levels for a move |

Both are one command and one Undo that takes back both files. That the other table shows a relation too is put off (the amendment of 2026-12-04).
