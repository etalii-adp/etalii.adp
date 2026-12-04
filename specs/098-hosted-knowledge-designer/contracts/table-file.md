# Contract: the `.adp` file of a knowledge table

What the file of a knowledge table holds in the solution IDE concept (`hosts/_experiments/hosted/`), how a level names it, how it is written, how it is read after a merge, and which errors it gives. The key words **MUST**, **MUST NOT**, **SHOULD** and **MAY** are those of RFC 2119 and RFC 8174. The names and their meaning are those of the Knowledge designer's definition ([`definitions/designers/knowledge.md`](../../../definitions/designers/knowledge.md)) wherever the definition has them (FR-005); section 7 lists what differs. `project-format.md` of the concept gets this as a section of its own, and is the one place it is said once the feature is built.

## 1. The file, and how a level names it

- A knowledge table is one file, `<name>.adp`, in the folder of its level, beside the other documents. `<name>` is made of the table's name as every file name of an element is (`project-format.md`, section 4), and **MUST NOT** be empty: a file named `.adp` is the settings of a folder.
- The `.adp` of the level enters the table as one line of `children` with its id and its file and nothing else:

```yaml
children:
  - { id: cj8pkwig2c0z648oyjl1ljawa, file: risks.adp }
```

- The table's name, kind and icon are in its own file. The `id` of the file **MUST** be the `id` of the entry.
- A file `<name>.adp` in the folder of a level that no entry names, that reads as a table, and whose kind the level takes is an element of the level, after the entered ones, as a subfolder with an `.adp` is.
- The root folder's `.gitattributes` **MUST** hold the line `*.adp text eol=lf merge=union`, which covers the settings of a folder and a table's file alike. The line `.adp text eol=lf merge=union` of a project made before this feature covers the settings of a folder only (`git check-attr merge -- a/risks.adp` answers `unspecified`).

## 2. The document

A YAML 1.2 document, in UTF-8 without a byte order mark, with LF line endings, ending in one newline, as every `.adp`. Its keys, in the order they are written:

| Key | Holds | Written |
| --- | --- | --- |
| `id` | The table's id: a ShortGuid, 25 characters of `0-9a-z` | Always |
| `name` | The table's name, as the person gave it | Always |
| `kind` | `adp/knowledge-designer` with its version, as `adp/knowledge-designer@0.0.1` | Always |
| `icon` | An icon chosen in place of the icon of its kind | When chosen |
| `activeView` | The id of the view the table was last left in | When it is not the first view |
| `properties` | The properties, in the order of the columns (section 3) | Always: a table has its title property |
| `views` | The views, in the order of the tabs (section 4) | Always: a table has a view |
| `rows` | The rows, in their order (section 5) | When it has any |

Every line of the file is whole by itself: a key with its value, a key that starts a list, or one entry of a list between braces, with everything of that entry on its line. A text is written between double quotes, with a line end in it as `\n`. Lines of comment before the first key are kept when a program writes the file; a comment anywhere else is not.

```yaml
id: cj8pkwig2c0z648oyjl1ljawa
name: "Risks"
kind: adp/knowledge-designer@0.0.1
properties:
  - { id: name, name: "Name", type: text, title: true }
  - { id: severity, name: "Severity", type: selection, options: [{ id: high, name: "High", colour: red }, { id: medium, name: "Medium", colour: orange }, { id: low, name: "Low" }] }
  - { id: chance, name: "Chance in 5", type: number }
  - { id: threatens, name: "Threatens", type: relation, target: 6ya0hsyna514n8p8mr5y4ljwy }
  - { id: handled, name: "Handled", type: checkbox }
  - { id: seen, name: "Seen in", type: link }
views:
  - { id: all, name: "All risks" }
  - { id: open, name: "Open risks", columns: [{ property: chance, width: 96 }, { property: seen, visible: false }], sorts: [{ property: severity }, { property: chance, direction: descending }], filter: [{ property: handled, operator: is-not-checked }], groupBy: severity }
rows:
  - { id: no-tariff, cells: [{ property: name, text: "The regulator does not approve a tariff by the hour" }, { property: severity, option: high }, { property: chance, number: 2 }, { property: threatens, rows: [{ row: tariff }, { row: default }] }, { property: seen, item: dgzx32t3uemb8gyxi0q513wcg }] }
```

## 3. A property

One line of `properties`. Its keys, in the order they are written:

| Key | Holds | Written |
| --- | --- | --- |
| `id` | The property's id, by which cells and views name it | Always |
| `name` | Its name. Two properties of one table **MUST NOT** have one name, ignoring case | Always |
| `type` | `text`, `number`, `checkbox`, `date`, `dateTime`, `time`, `selection`, `multipleSelection`, `relation` or `link` | Always |
| `title` | `true` for the title property: exactly one property of a table, and its type is `text` | When `true` |
| `options` | For a selection and a multiple selection: its options in their order, each `{ id, name, colour }` with `colour` written when it is not `default` | When it has any |
| `target` | For a relation: the id of the item that holds the table whose rows it names | When it is not this table |
| `limit` | For a relation: `one` where a cell holds one row | When `one` |
| `parent` | For a relation to this table with `limit: one`: `true` where it says which row a row is under | When `true` |
| `backlinkName` | The name a relation has on the other table. Kept as written; nothing sets or reads it (the amendment of 2026-12-04) | As it was read |

A colour is `default`, `orange`, `yellow`, `green`, `blue`, `purple`, `red` or `teal`. The definition's `gray`, `brown` and `pink` are read, kept as written and drawn as `default`.

A change of type keeps a relation's `target`, `limit` and `parent` and a selection's `options` until the property is deleted, as the definition says.

## 4. A view

One line of `views`. Only `id` and `name` are always written; every other key only when it differs from its default.

| Key | Holds | Default |
| --- | --- | --- |
| `id`, `name` | The view's id and the name on its tab | |
| `columns` | The columns that differ from the default, in the order they show; the other properties follow in the order of `properties`. Each `{ property, visible, width, wrap, calculate }`: `width` a whole number of pixels, at least 32; `calculate` one of the definition's calculations | Every property visible, at the default width, not wrapped, without a calculation |
| `sorts` | The sorts, the first first, each `{ property, direction }` with `direction` written when `descending` | None |
| `filterMatch` | `any` where one condition of the view's own list is enough | `all` |
| `filter` | Conditions and groups. A condition is `{ property, operator, <key>: <value> }`, the value under the key a cell of that property would use; a group is `{ match: all \| any, conditions: [...] }`. Groups nest to three levels, counting the view's own list | None |
| `groupBy` | The id of the property the rows are grouped by | Not grouped |
| `hideEmptyGroups` | `true` where groups without rows are not shown | `false` |
| `freeze` | The id of the last property that stays in sight when the table scrolls sideways | None |
| `groupOrder`, `hiddenGroups`, `collapsed` | Lists of group keys: the order shown, the groups not shown, the groups folded. A key is an option's id, a related row's id, `true`, `false`, or `none` for rows without a value | Empty |

The operators of a type are the definition's ("Values"); `is-empty` and `is-not-empty` are of every type. A property of type `link` has `is-empty` and `is-not-empty` alone, sorts by the name of the item, and has the calculations of every type.

## 5. A row

One line of `rows`: `{ id, cells: [...] }`, `cells` written when the row has a value. A cell is `{ property, <key>: <value> }`:

| Type of the property | Key | Value |
| --- | --- | --- |
| `text` | `text` | A text |
| `number` | `number` | A number, in its shortest form |
| `checkbox` | `checked` | `true`. A box that is not ticked has no cell |
| `date` | `date` | `"YYYY-MM-DD"` |
| `dateTime` | `dateTime` | ISO 8601 with its offset, as entered |
| `time` | `time` | `"HH:MM"` or `"HH:MM:SS"` |
| `selection` | `option` | The id of an option |
| `multipleSelection` | `options` | `[{ option: <id> }, ...]` |
| `relation` | `rows` | `[{ row: <id> }, ...]`: ids of rows of the table `target` names |
| `link` | `item` | The id of an item of the project |

A value that no longer fits its property's type, as after a change of type that could not convert it, stays under its old key. A cell that names a property that is gone, an option that is gone or a row that is gone is kept as written.

## 6. Writing

- A writer writes a table in one form, the form of this contract, as the writer of a folder's `.adp` does. A file in that form that is read and written again **MUST** be the same text, byte for byte, and a table that was not changed **MUST NOT** be written at all (FR-003). A change then differs from the file before in the lines of what changed alone: a changed property, view or row is its line written anew in its place, an added one is one line added at its place in its list, a deleted one is its line taken out.
- A file that is read in another layout of YAML, as one written by hand, or with what a merge left in it, is written in this form at its next change.
- A key is written only when the tables above say so, in their order. A list key (`properties:`, `views:`, `rows:`) is written once.
- A program that makes a table writes what its tool starts one with, the small table the showcase gives a new one, with a new id, the name the person gave it and its kind.
- Renaming a table changes its `name` line, the name of its file and the `file` of its entry in the level. Giving it an icon changes its `icon` line. Moving it moves its file and its entry. Deleting it deletes both.

## 7. Where it differs from the definition

| The definition | This file | Why |
| --- | --- | --- |
| DED's envelope (`ded`, `designer`, a document id of 8 characters) | `id`, `name`, `kind`, `icon` of an `.adp` of the concept | The file is an element of a level of the concept (FR-001) |
| A mapping of several lines for every entry | One line an entry, in flow style | A union merge keeps a line whole (FR-002, FR-004) |
| `target` is a link `$<document-id>@<file name>`; a related row is a link to the row | `target` is the id of the item that holds the table; a related row is the row's id | Links are out of scope; an item's id does not change when it is renamed or moved |
| Nine types | And `link`, with the cell key `item` | The concept's link to an item is kept (FR-005) |
| Ten colours | Eight: `gray`, `brown` and `pink` are kept and drawn as `default`, and `teal` is the concept's | FR-028: no colour the concept did not have |
| CRLF | LF | As every `.adp` (`project-format.md`, section 3) |
| An unticked checkbox may be `checked: false` | No cell | One line fewer to differ; read alike |
| Unknown keys are kept and reported | An unknown key is an error (section 9) | As every `.adp`: a program does not write a file it cannot read whole |
| `backlinkName` shows a column on the other table | Kept as written, not used | The amendment of 2026-12-04 |

## 8. Reading after a merge

A reader **MUST** read what a union merge of git can leave:

| Found | Read as |
| --- | --- |
| `properties`, `views` or `rows` more than once | One list each, in the order of the file |
| An entry under another list than its own | What it is by its keys: with `type` a property, with `cells` or with `id` alone a row, otherwise a view |
| The same line twice | One entry |
| Two different lines with one id in one list | An error (section 9) |

## 9. Errors

Each is an error of spec 096 (its FR-024 to FR-026): in the error panel with what is wrong, the table disabled and not written by its tool, opened as text from its row, and gone when the file is repaired. A table is never drawn from a file that could only partly be read (FR-010).

| Code | When | Message |
| --- | --- | --- |
| `unreadable-settings` | The file is not YAML, is empty, holds a key the form does not know, a key of the document twice, or an entry that is none of the forms | `<path> cannot be read. <what is wrong>.`: a key of the document by its name, and what is wrong in an entry with its line |
| `unreadable-settings` | Two different lines with one id in one list | `<path> cannot be read. The <property, view or row> "<id>" is there twice, on lines <a> and <b>; take one of them out.` |
| `id-mismatch` | The file's `id` is not the id of its entry in the level | As for a folder whose `.adp` has another id than its entry |
| As spec 096 has it for an entry whose file is gone | The entry's file is not there | `"<name>" is entered in <level>/.adp and its file, <path>, is not there.` |
| `conflict` | The file holds git's conflict markers, or git lists it as unmerged | As for every file |

What the definition calls findings of the content are no errors: a cell, a sort, a condition, a grouping or a freeze that names something that is gone, a value under another type's key, and a table without a title or without a view. The table opens without what is missing, shows it where the definition says, and removes nothing by itself.

## 10. The warning for `.gitattributes`

A project that has a table's file and whose root `.gitattributes` does not give `*.adp` the attributes `text`, `eol=lf` and `merge=union` gets the warning spec 096 gives a root folder that lacks a line, naming the line `*.adp text eol=lf merge=union`. A project without a table's file is as it was.
