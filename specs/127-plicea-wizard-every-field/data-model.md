# Data Model: A New Project Wizard for Every Field of Work in Plicea

Nothing here is a file of a project. The catalogue's part is in the storage contract; the rest lives in the page.

## Field (catalogue)

| Field | Type | Rule |
| --- | --- | --- |
| `id` | text | A purpose's field (`think`, `write`, `software`, ...) |
| `label`, `about` | text | From `PURPOSES`; for software, said beside it in `kind.ts` |
| `icon` | text | Of the symbols |
| `tools` | list of tool ids | Those loaded that are of it; a field with none is not handed out |
| `software` | yes or no | True for the one field that opens to the kinds of solution |

## Tool (catalogue)

| Field | Type | Rule |
| --- | --- | --- |
| `id`, `kind` | text | The tool's folder name and its kind's name |
| `label` | text | The kind's name as New shows it |
| `about` | text | `discovery.about` |
| `keywords` | list of text | `discovery.keywords` |
| `field` | field id | From `discovery.purpose` |
| `icon`, `picture` | text | The picture is the address of the small one, or empty |
| `usual` | yes or no | `discovery.usual` |
| `here` | yes or no | Whether it runs where the catalogue was asked |
| `option` | text | `tool-<id>`: the option that keeps it, which its recipe needs |

## Answers (page, added to spec 125's)

| Field | Type | Rule |
| --- | --- | --- |
| `fields` | list of field ids | In the order chosen; empty for an example or an empty project |
| `sizeId` | text | Set only while the field of software is chosen |
| `optionIds` | set | Now also holds `tool-<id>` of kept tools |

`description`, `proposals` and the answers to the questions are state of the open page and no part of the answers.

## Proposal (page)

| Field | Type | Rule |
| --- | --- | --- |
| `tool` or `choice` | id | A tool, or a choice of the detailed way |
| `reasons` | list of words | The typed words that fit, in the order typed; never empty |
| `fit` | number | Higher fits better; the order shown |

## Transitions

- Choosing a field adds it and keeps its usual tools; choosing it again takes it and the tools nobody touched away.
- Choosing software shows the kinds; choosing a kind works as in spec 125.
- Keeping a proposal adds its tool and its field; nothing else changes.
- Typing changes the proposals only.

## Kept answers (browser)

Spec 125's entry, version 2: `left` and `last` gain `fields`. Version 1 is read with `fields` set to software where it has a kind. No description, no proposal.
