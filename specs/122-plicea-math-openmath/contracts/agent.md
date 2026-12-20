# Contract: agent functions (name `openmath`)

Each with meta (title, effect); parameters typed and asserted; no parameter named `item`; formulas as Popcorn text (checked, faults told back).

| Function | Does | Parameters |
| --- | --- | --- |
| read_sheet | reads | (none): cards with ids, places, steps as Popcorn, relations, reasons, frames, definitions, problems |
| find_symbols | reads | query: string, limit?: integer |
| describe_symbol | reads | cd: string, name: string |
| add_formula | adds | popcorn: string, x?: number, y?: number, label?: string |
| add_step | adds | after: string (card or step id), popcorn: string, relation?: string (cd.name), why?: string |
| add_branch | adds | from: string (step id), popcorn: string, relation?: string |
| replace_formula | changes | step: string, popcorn: string |
| replace_term | changes | step: string, term: string (term id or path like 1.2), popcorn: string |
| set_step | changes | step: string, relation?: string, why?: string |
| make_definition | changes | step: string, term: string, name: string |
| put_definition_back | changes | definition: string |
| rename_variable | changes | step: string, from: string, to: string |
| set_attribution | changes | step: string, term: string, key: string (cd.name), popcorn?: string (absent removes) |
| move_cards | changes | cards: string[], dx: number, dy: number |
| frame_cards | adds | cards: string[], title: string |
| remove | removes | ids: string[] |
