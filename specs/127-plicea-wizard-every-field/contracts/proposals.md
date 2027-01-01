# Contract: how a description becomes proposals

`proposalsOf(description, tools, choices)` returns at most six proposals, best first. It reads nothing but its arguments.

## Rules

1. Words are compared in lower case, without punctuation; a trailing "s", "es" or "ing" is not part of a word; words that say nothing ("a", "the", "for", "want", "need", "project" and the like) are left out.
2. A tool is proposed only if a typed word is one of its keywords or a word of its name, or two typed words are in its sentence. A keyword of several words fits when all of them are typed next to each other.
3. Every proposal names the typed words that made it fit. A proposal without a reason does not exist.
4. A word that many tools have counts for less than one few have.
5. A tool that does not run here comes after every tool that does.
6. Equal fits keep the catalogue's order. The same arguments give the same result.
7. A choice of the detailed way is proposed as that choice in the field of software when a word of its name is typed.
8. An empty description, or one nothing fits, gives no proposals; the page then says that nothing fits and shows the fields.
9. The description is an argument only: the function keeps nothing, and the page puts it in no request, no kept answer and no log.

## Held by

`test/unit/wizard-guide.test.ts`: each rule with tools made up for the test, and the twenty descriptions of `fixtures/wizard-descriptions.json` against the real catalogue (eighteen of twenty among the first three). A page walk types a description that holds a marker word, makes the project, and finds the marker in neither the browser's storage, nor the project's files, nor any request (rule 9, SC-009).
