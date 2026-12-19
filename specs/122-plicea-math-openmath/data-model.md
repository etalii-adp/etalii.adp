# Data Model: OpenMath Designer

- **Object** (meaning.ts): `OMS{cd,name,cdbase?}`, `OMV{name}`, `OMI{value:bigint as text}`, `OMF{dec|hex}`, `OMSTR{text}`, `OMB{base64}`, `OMA{head, args}`, `OMBIND{binder, vars, body}`, `OMATTR{pairs:[key OMS, value Object|foreign], object}`, `OME{symbol, args}`, `OMR{href}`, `OMFOREIGN{encoding, xml}`; each with optional `id` and the span of its element.
- **Dictionary**: name, base, status, description, symbols; **Symbol**: cd, name, role (application, binder, attribution, semantic-attribution, error, constant), description, signature arity (min, max) from STS, examples.
- **Notation**: symbol → form and precedence; used both ways.
- **Sheet** (library `sheet.ts`): cards, steps, frames. A step's formula is the edit tree of its object; its relation (for steps after the first) is a symbol of `relation1`/`logic1`; its reason a string.
- **Definition**: a card marked definition whose step is `prog1.assign($f, body)` with an id; a use is `OMR href="#id"`, drawn as the name.
- Validation: ids unique, references resolve, no reference cycle, arity within signature, binder has variables, no variable bound twice in one binder.
