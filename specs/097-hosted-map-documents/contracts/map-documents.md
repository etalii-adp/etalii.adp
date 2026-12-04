# Contract: the files of the map documents

What the file of a mind map, a Wardley map, a map view and GeoJSON data holds in a project on disk, how the solution IDE concept writes it, and when it is an error. It adds to `hosts/_experiments/hosted/project-format.md`, which says how a level lists such a file and what an error of a project's files is; nothing of that changes.

The key words **MUST**, **MUST NOT**, **SHOULD** and **MAY** are to be read as in RFC 2119 and RFC 8174.

The shapes are the ones the showcase reads today. They are not the formats their endings name elsewhere: an `.mm` here is not FreeMind's XML and an `.owm` is not the text of OnlineWardleyMaps. Reading and writing those is a later feature.

## 1. What every one of the four files is

1. The file **MUST** be text as `project-format.md` has it, and its text **MUST** be one JSON value, an object.
2. A file the concept writes **MUST** be that object as `JSON.stringify(value, null, 2)` writes it, followed by one line end: two spaces a level, every member of an object and every entry of a list on a line of its own, and an empty object or list as `{}` or `[]`. The members **MUST** be written in the order the tool holds them, which is the order they were read in, with a new member last.
3. A file that is laid out otherwise **MUST** be read all the same. The first change a tool makes to it lays it out as rule 2 says.
4. Opening a document **MUST NOT** write its file. A document that is written as it already is **MUST** leave its file as it is.
5. A member a tool does not know **MUST** be kept when the tool writes the file.

## 2. A mind map, `.mm`

| Member | Is | Rule |
| --- | --- | --- |
| `root` | A node | **MUST** be there |

A node:

| Member | Is | Rule |
| --- | --- | --- |
| `text` | A string | **MUST** be there |
| `note` | A string | **MAY** be there |
| `link` | A string, the id of an item of the project | **MAY** be there |
| `children` | A list of nodes | **MAY** be there |

## 3. A Wardley map, `.owm`

| Member | Is | Rule |
| --- | --- | --- |
| `components` | A list of components | **MUST** be there |
| `needs` | A list of pairs of numbers | **MUST** be there. Each number **MUST** be the place of a component in `components`, counted from 0 |

A component:

| Member | Is | Rule |
| --- | --- | --- |
| `name` | A string | **MUST** be there |
| `visibility` | A number from 0 to 1 | **MUST** be there |
| `evolution` | A number from 0 to 1 | **MUST** be there |
| `user` | `true` or `false` | **MAY** be there |
| `evolving` | A number from 0 to 1 | **MAY** be there |
| `link` | A string, the id of an item of the project | **MAY** be there |

## 4. A map view, `.gmap`

| Member | Is | Rule |
| --- | --- | --- |
| `layers` | A list of layers | **MUST** be there |
| `at` | A pair of numbers, longitude then latitude | **MAY** be there |
| `zoom` | A number | **MAY** be there |
| `shows` | `"map"` or `"table"` | **MAY** be there |

A layer:

| Member | Is | Rule |
| --- | --- | --- |
| `name` | A string | **MUST** be there |
| `colour` | A string, one of the colours of the concept | **MUST** be there |
| `data` | A string, the id of an item of the project that is GeoJSON data | **MAY** be there. A layer without it, or whose item is gone or cannot be read, draws nothing |
| `filter` | A string, as `load >= 80 AND status = 'open'` | **MAY** be there |
| `hidden`, `labels` | `true` or `false` | **MAY** be there |

## 5. GeoJSON data, `.geojson`

GeoJSON as RFC 7946 has it, kept to what the tool reads:

| Member | Is | Rule |
| --- | --- | --- |
| `type` | `"FeatureCollection"` | **MUST** be there |
| `features` | A list of features | **MUST** be there |

A feature:

| Member | Is | Rule |
| --- | --- | --- |
| `type` | `"Feature"` | **MUST** be there |
| `id` | A string | **MUST** be there |
| `geometry` | An object with `type`, one of `"Point"`, `"LineString"` and `"Polygon"`, and `coordinates`: a place, a list of places, or a list of lists of places, where a place is a pair of numbers, longitude then latitude | **MUST** be there |
| `properties` | An object whose values are strings, numbers, `true` or `false`; `name` is what the feature is called | **MUST** be there |

## 6. When a file is an error

A file of one of the four kinds is the error "A file its tool cannot read" of `project-format.md`, section 9, when it

1. is empty, or holds white space alone;
2. is not JSON;
3. is JSON and breaks a **MUST** of sections 2 to 5.

The error **MUST** name the file from the project's root folder and say which of the three it is: for the second what the reader of JSON said, and for the third the first member that is wrong, by its path in the document.

While the error is there, the tool **MUST NOT** draw a document from the file and **MUST NOT** write it. The file **MUST** be opened as text from the error's row in the Problems, and a text that is saved there and is no longer an error **MUST** take the error away without a reload.

A file with conflict markers is the conflict `project-format.md` has, and is resolved as one. A file that is not text is the error `project-format.md` has for that.

## 7. A new document

A document that is added in the IDE **MUST** get a file that holds what the showcase gives a new document of its kind, laid out as section 1 says: for a mind map a central topic with the name of the document and its first branches, for a Wardley map and GeoJSON data their first entries, for a map view no layers.
