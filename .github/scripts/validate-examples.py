"""Validates every example in specifications/, and every tool definition in definitions/, against its specification's
schema (constitution principle II).

An example is a DISL specification (`*.dis`), a DID definition (`*.did`), an FBL document (`*.fbl`), a DESL
specification (`*.des`), a DED definition (`*.ded`), or a `*.json` file that names its schema in `$schema`. The extension decides the schema: `*.dis` against
`disl.schema.json#/$defs/Specification`, `*.did` against `did.schema.json#/$defs/Definition`, `*.fbl` against
`fbl.schema.json#/$defs/Document`, `*.des` against `desl.schema.json#/$defs/Specification`, `*.ded` against `ded.schema.json#/$defs/Definition`. A DED definition
whose designer type has a file schema in definitions/designers/ (DESIGNERS below) is validated against that one, which
refines DED's. A Markdown definition (`*.md` under `specifications/ded/`, the specification document aside) has its
envelope on line 1 (DED section 2); it is read into `ded` and `designer` and validated as a DED definition, and one
without the envelope fails. A Markdown definition whose envelope names the Hierarchical Requirement Designer
(`etalii/hierarchical-requirement`), under `specifications/ded/` or `definitions/designers/examples/`, is read whole, by
a reader written for that designer type (`requirements_from_markdown`, as `knowledge_from_xml` is written for the
Knowledge designer), which takes its expressions from the designer type's binding and specification and follows the
`bullets` family (FBL 0.7, section 4.8): into the JSON form `hierarchical-requirement.schema.json` describes, which is
validated, and into what reading it would report, each a failure at its line: a bullet in no known form, a number an
earlier entry carries, a mention or an assessment that names nothing, and a requirement out of place (at the top level,
or anything nested in a requirement). An entry written `ITEM-NEW` or `REQ-NEW` is not a failure. A Markdown definition whose envelope names the post-incident review designer (`etalii/post-incident-review`) is read by `reviews_from_markdown`, through that designer type's binding with the `BulletsModel` below, into the JSON form `post-incident-review.schema.json` describes, an item in no known form, a number given twice and a mention that names nothing each a failure at its line (spec 086). A Markdown definition whose envelope names the prompt queue designer (`etalii/prompt-queue`) is read by `queues_from_markdown` the same way, into the JSON form `prompt-queue.schema.json` describes, an item under Prompts in no known form a failure at its line (spec 111). A designer type's
registration (`*.adp` under `definitions/designers/examples/`) is parsed as the registrations under `specifications/fbl/`
are. A `$schema` the example names must agree with that; its part before `#`
is matched against the `$id` of a `*.schema.json` in this repository, so the schemas in the same commit are used,
never the published ones. All schemas are loaded into one registry, so DID's references to DISL resolve. A `$schema`
naming an earlier version of DISL or DID (0.1) is read against the current schema, because 0.2 keeps every 0.1 document valid.

The legacy fixtures under `specifications/*/legacy/` keep the identifiers of the earlier combined format, and the `.disl`
extension DISL specifications had before `.dis`, which DISL and DID still read as deprecated aliases (DISL section 18,
DID section 11). They are validated through the alias
table below. A file outside a `legacy/` folder that uses a deprecated alias fails: aliases are read, never written.

Two FBL formats are not JSON documents and get their own treatment (spec 005, contracts/validator.md). An `.adp`
registration under `specifications/fbl/` is parsed from its line form into `fbl.schema.json#/$defs/Registration`
(FBL section 8). A `fixture.json` under `specifications/fbl/fixtures/` is validated against `$defs/Fixture` and then
replayed: every step's splices must turn the document before the step into the document it expects, byte for byte,
and an undo must return the document the undone edit started from (FBL section 15.3), its splices listed under the
operations of the splices they invert, as a redo's are. (FBL 0.10) A splice that names a `file` writes a file beside
the input, the body a registration names or a sidecar: that file is replayed from its bytes beside the input, the
step's `expectFiles` gives its bytes after the step, and an undo or a redo is checked over the input and those files
together. A fixture with a `template` (`{name, origin}`) states that its input is the new document the binding's
template gives for that file name and origin (FBL section 13): the template is written with its placeholders replaced,
`{key:lower}` included, and compared with the input byte for byte. A `setting` step
on a block the fixture's binding declares with `history: false` is no step of the history (FBL 0.7, section 7.1); an
undo or redo of an edit made before it is checked by what each of its splices replaces and writes, since that block's
write stands between. An `.adp` registration's blocks besides `layout:` and `identities:` are read into `blocks`,
declared or not, and what follows the blocks is kept, as FBL 0.7 section 8.1 says. Every `*.fbl` that validates is
then checked for its names (FBL section 14.1, step 4): every rule a `parent`, `cascade`, `reference.to`, `within` or
`files` names exists in its binding (in the `bullets` family `within` names sections), and a reference's `by` is an attribute every rule it names binds, or `id` when
every rule it names stores its id with `id.from` (the specification languages reserve `id`, so it is never an attribute's name).
It is also checked for its constants (FBL 0.8, section 14.1, step 6): an insert's `constant` stands only on a rule that
reads the yaml or json family, and none of its keys is a key the same rule writes, through a writable attribute
binding, its id or one of its ends. And it is checked for its origins (FBL 0.10, section 14.1, step 6): every
origin a rule's `origins` lists, and every origin `registration.resource.byOrigin` names, is one of the binding's
`claims.origins`. The `*.fbl` documents under `specifications/fbl/refused/` are the other way
round: each must be valid against the schema and refused by one of these checks, and the run fails when one is
accepted.
The fixtures under a folder named `*-equivalence` read one model in different formats: their `read` must be identical.
(FBL 0.23) A folder `specifications/fbl/fixtures/links-*` is one workspace of links (FBL section 17): its documents are
read for their document ids, elements and links, every link is resolved and rewritten as sections 17.3 and 17.4 say,
and the result must be what its `conformance.json` lists, link by link.
A fixture whose binding is of the `grammar` family is also **read** (FBL 0.11, the reading check of spec 066's
research R20): its input, or the body its registration names, is parsed with Python Lark under the binding's grammar,
lexed by ATD section 3.6's rule, which is Lark's contextual lexer's (a keyword a pattern terminal of its priority
matches whole is read as that pattern, then retyped when the match spells it; the rest by priority first), read whole or,
with `recover`, unit by unit and inside blocks as FBL section 4.9 says; the rules' `at` select the entries, the first
rule in the binding's order whose `when` holds taking an entry; ids and attribute values are read through `{node}`
slots with `match` and `escape`, a `many` attribute (by the tool type's metamodel) taking every node its slot and its
`gather` reach, and `{value}` and `{parent}` slots; the views of the binding's block rules for the reading's origin give
the selected view, inside which alone `selectedView` rules read. The tool type is found by its origin, the
registration's or, for a body opened alone, the first the binding claims: its `typeMap` puts a type mapped as the
diagram into the document's attributes (a list gathering every entry's items, a single value the first) and leaves out
a relation, and its metamodel gives each attribute's type, so that an int reads as a JSON number. What is compared is
what the fixture's `read` states: `elements` in reading order (type, the id where FBL reads one, `parent` by its
place, and the attributes named), the `document`'s attributes named, `findings` by rule and line among the codes this
check reads (GRAMMAR_FINDINGS), and `unreadable`. It plans no edit; splices stay checked by replay. An element whose id
FBL does not read (no `id.from`, or a slot that reaches nothing) has the id DISL gives it, which is not compared.
A registration with a `legacyLayout` also has its legacy layout file read (FBL section 8.7): its keys case-insensitively,
a key written twice reported as fbl.duplicate-key at its line and a key of the view that names no element of the body as
fbl.stale-view-data.
FBL 0.12: a `{node}` slot with `items` reads a list of structured values, one map of its item attributes per node; an
attribute binding's `map` is applied to what a slot reads. Ids kept in the sidecar (`id.sidecar`) are read by kind and
natural key, the key computed by CEL with `parent` the containing element's entry, later holders of one key keyed with
`ordinal`: from the registration's `identities:` block, or, without one, from the legacy identities file, a JSON array
of `{id, kind, key}` whose entries of a kind no rule declares are reported as fbl.stale-view-data at their line. An
element with no stored id is read with one DISL makes, and the fixture must not give it a stored one. When the tool type
of the reading is read by a plugin rather than through FBL, it has no typeMap for the binding, and the reading is the
binding's alone, as a host's conformance run reads it: every rule's type is its own, a value is the text the slot reads
(a number where the binding gives `number`), compared with a fixture's number or bool that it is written as, and with
a fixture's list as all the values the slot reaches.
FBL 0.15: a slot's selector may reach up with `..` and across with `+`; `or` names further slots, the first present read;
`expand` reads a term through the body's `prefixes`, a prefix no declaration in force names making the body unreadable;
`ordinal` reads a node's number in the body's `ordinals`, and `name` its name; `escape` takes `sequences` and `unicode`;
and `body.order` `closed` reads the elements in the order their entries end.
FBL 0.16: an insert's `continues` and a remove's `parts` and `whole` are checked to stand in the grammar family, the keys
of `continues.same` to be attributes of the rule, and `whole` to stand beside `parts`; `replace-separator` is replayed as
every splice is.
FBL 0.18: a `{node}` slot with `holds` reads a bool, true when a node it reaches has that value, ASCII letters compared
without regard to case, and false when none does. An attribute binding with `holds` is checked to stand on its own slot
of the grammar family, writable only with a `create`, and on an attribute that is a single-valued `bool` in the tool
type's specification.
FBL 0.13: a `{node}` slot with `split` reads the items its value is cut into at that text, each without the white space
around it, an empty piece no item, each item's escapes resolved after the cut; a reading of an origin no tool type
has, a fixture's own binding, is the binding's alone too. An attribute binding with `split` is checked, as one with
`items` is, to bind a `many` attribute, and a slot's `split` to hold neither character of its `escape`.


Every `*.dis` that validates is checked for the names DISL 0.4's constructs refer to (DISL section 14.1): a compartment's
`groupBy` names an attribute of every item type it lists, of an enumeration type; a `force` layout's `tiers` name node
types of the metamodel; and `persistence.view.bind` is used only with `format: "fbl"`, for kinds that `view.store` lists.
It is also checked for its relation flags (DISL 0.6, sections 4.7 and 14.1 step 6): the relation types are put in their
C3 linearisation, a cycle or an order C3 cannot make being a problem; each of `directed`, `allowSelfLoops` and
`allowParallel` has the value of the nearest type in it that states the flag, else the section 4.9 default; a relation
type that states a flag only narrows every direct supertype's value (`true` to `false`, and `directed` never differs);
and one that does not state it has supertypes that agree on it. The `*.dis` documents under `specifications/disl/refused/`
are, like the FBL ones, each valid against the schema and refused by one of these checks, and the run fails when one is
accepted. The findings a definition gives (such as `service-calls.findings.json`) are validated against
`$defs/ValidatorOutput` only; the hosts' tests compute them.

The grouping fixtures (`specifications/disl/fixtures/grouping/*.json`, DISL 0.9, section 12.4) are validated against
`$defs/GroupingFixture`, and each must name it, have one group per key, and hold every item of its list in exactly one
group; the hosts' tests evaluate them.

A diagram type whose file has a JSON Schema beside its definition (`definitions/diagrams/<name>.schema.json`) shows a
complete file in the first YAML block of its companion `<name>.md`; that example is validated against the schema, read
without turning moments into timestamps.

Prints one line per example and exits 1 when any example is invalid or names an unknown schema.
"""
import copy
import json
import operator
import re
import sys
import xml.etree.ElementTree as ElementTree
from pathlib import Path
from urllib.parse import urljoin

from jsonschema import Draft202012Validator
from lark import Lark, Token, Tree
from lark.lexer import Lexer
from lark.exceptions import UnexpectedInput
from lark.parsers.lalr_analysis import Shift
from referencing import Registry, Resource

repository = Path(__file__).resolve().parents[2]
root = repository / "specifications"
# The tool definitions (definitions/diagrams/*.dis and, later, designers and editors) are checked the same way.
folders = [root, repository / "definitions"]

DISL = "https://akmeon.net/disl/schema/0.2/disl.schema.json#/$defs/Specification"
DID = "https://akmeon.net/did/schema/0.2/did.schema.json#/$defs/Definition"
FBL = "https://akmeon.net/fbl/schema/0.1/fbl.schema.json#/$defs/Document"
DESL = "https://akmeon.net/desl/schema/0.1/desl.schema.json#/$defs/Specification"
FBL_REGISTRATION = "https://akmeon.net/fbl/schema/0.1/fbl.schema.json#/$defs/Registration"
FBL_FIXTURE = "https://akmeon.net/fbl/schema/0.1/fbl.schema.json#/$defs/Fixture"
DED = "https://akmeon.net/ded/schema/0.1/ded.schema.json#/$defs/Definition"
KNOWLEDGE = "https://akmeon.net/definitions/designers/knowledge.schema.json"
HIERARCHICAL_REQUIREMENT = "https://akmeon.net/definitions/designers/hierarchical-requirement.schema.json"
POST_INCIDENT_REVIEW = "https://akmeon.net/definitions/designers/post-incident-review.schema.json"
PROMPT_QUEUE = "https://akmeon.net/definitions/designers/prompt-queue.schema.json"
CURRENT_EXTENSIONS = {".dis": DISL, ".did": DID, ".fbl": FBL, ".des": DESL, ".ded": DED}
CURRENT_VERSION_KEYS = {"disl": DISL, "did": DID, "fbl": FBL, "desl": DESL, "ded": DED}
# The file schema of each designer type whose DED definitions have one, by the origin in their `designer` key.
DESIGNERS = {"etalii/knowledge": KNOWLEDGE, "etalii/hierarchical-requirement": HIERARCHICAL_REQUIREMENT,
             "etalii/post-incident-review": POST_INCIDENT_REVIEW, "etalii/prompt-queue": PROMPT_QUEUE}
# A designer's examples are documents in the formats its bindings read (definitions/designers/examples/).
designer_examples = repository / "definitions" / "designers" / "examples"

# Alias table: each deprecated identifier and the current schema reference it is read as.
LEGACY = "https://akmeon.net/dedl/schema/0.1/dedl.schema.json"
ALIAS_SCHEMAS = {LEGACY: DISL, LEGACY + "#/$defs/Definition": DISL, LEGACY + "#/$defs/Document": DID}
ALIAS_EXTENSIONS = {".dedl": DISL, ".disl": DISL}
ALIAS_VERSION_KEYS = {"dedl": DISL, "dedlDocument": DID}

# Earlier versions: every 0.1 document is a valid 0.2 document (DISL and DID, "Changes from 0.1"), so a document that
# names a 0.1 schema is read against the current one. These are versions, not deprecated aliases, and are allowed anywhere.
PREVIOUS_SCHEMA_IDS = {
    "https://akmeon.net/disl/schema/0.1/disl.schema.json": "https://akmeon.net/disl/schema/0.2/disl.schema.json",
    "https://akmeon.net/did/schema/0.1/did.schema.json": "https://akmeon.net/did/schema/0.2/did.schema.json",
}

# The schemas moved from etalii.net/adp to akmeon.net (spec 104, FR-036): a document that names a schema at its former
# address is read against the same schema, unchanged in version, and is no deprecated alias.
FORMER_ADDRESS = "https://etalii.net/adp/"
CURRENT_ADDRESS = "https://akmeon.net/"


def current_address(uri: str) -> str:
    """Returns a schema address as akmeon.net names it, for an address at etalii.net/adp too."""
    return CURRENT_ADDRESS + uri[len(FORMER_ADDRESS):] if uri.startswith(FORMER_ADDRESS) else uri


def is_case_input(path: Path) -> bool:
    """Whether a conformance case names the file among its inputs: a tool's own data (a Helm chart carries its
    values.schema.json), which the case's conformance.json checks rather than this script."""
    for folder in path.parents:
        fixture = folder / "conformance.json"
        if fixture.is_file():
            inputs = json.loads(fixture.read_text(encoding="utf-8")).get("inputs", {})
            return path.relative_to(folder).as_posix() in inputs.values()
    return False


schemas = {}
editor_cases = repository / "definitions" / "editors" / "conformance"
for path in sorted([*root.rglob("*.schema.json"), *(repository / "definitions").rglob("*.schema.json")]):
    if editor_cases in path.parents or is_case_input(path):
        continue  # a document of an editor's case, such as a JSON Schema a JSON document names (spec 035, T066), or of another case
    schema = json.loads(path.read_text(encoding="utf-8"))
    schemas[schema["$id"]] = schema
former_addresses = {FORMER_ADDRESS + uri[len(CURRENT_ADDRESS):]: schema for uri, schema in schemas.items() if uri.startswith(CURRENT_ADDRESS)}
registry = Registry().with_resources(
    (uri, Resource.from_contents(schema)) for uri, schema in {**schemas, **former_addresses}.items()
)


def is_fbl_file(path: Path) -> bool:
    return (root / "fbl") in path.parents


def is_example(path: Path) -> bool:
    if path.name.endswith(".schema.json") or not path.is_file():
        return False
    if editor_cases in path.parents and path.name != "conformance.json":
        return False  # an editor's case's documents are its inputs, kept byte for byte and checked through its conformance.json
    if root / "atd" / "highlighting" in path.parents:
        return False  # generated by atd-grammar.py, which compares them; a TextMate grammar names a schema not kept here
    if path.suffix == ".adp":
        return is_fbl_file(path) or designer_examples in path.parents
    if is_fbl_file(path) and "fixtures" in path.relative_to(root / "fbl").parts and path.name != "fixture.json":
        return False  # a fixture's input and expected bodies are checked through its fixture.json
    if (path.parent / "conformance.json").is_file() and path.name != "conformance.json" and not path.name.startswith("drawing."):
        return False  # a conformance case's documents (a body in JSON among them) are checked through its conformance.json
    if designer_examples in path.parents and path.suffix in (".yaml", ".yml", ".xml", ".md"):
        return True
    if path.suffix == ".md":
        return path.parent == root / "ded" and not path.name.endswith("-specification.md") and path.name != "SPEC.md"  # SPEC.md is the spec-graph node
    return path.suffix in CURRENT_EXTENSIONS or path.suffix in ALIAS_EXTENSIONS or path.suffix == ".json"


MARKDOWN_ENVELOPE = re.compile(r"^<!--[ \t]+ded:[ \t]+(?P<ded>[^ \t]+)[ \t]+designer:[ \t]+(?P<designer>[^ \t]+)[ \t]+-->[ \t]*$")


def definition_from_markdown(text: str):
    """Reads the envelope of a Markdown definition, its line 1 (DED section 2), into the YAML and JSON form."""
    match = MARKDOWN_ENVELOPE.match(text.removeprefix("﻿").split("\n", 1)[0].removesuffix("\r"))
    if not match:
        raise ValueError("it has no envelope: line 1 is not '<!-- ded: <version> designer: <origin> -->'")
    return match.groupdict()


KNOWLEDGE_BOOLEANS = {"title", "computed", "parent", "visible", "wrap", "hideEmptyGroups", "checked"}
KNOWLEDGE_NUMBERS = {"width", "number"}


def knowledge_from_xml(text: str):
    """Reads a knowledge file's XML form into its YAML and JSON form (knowledge.md, section 3), so that one schema and
    one check serve the three. The root's `version` and `designer` are DED's envelope (DED section 3)."""
    root_element = ElementTree.fromstring(text)

    def attributes(element):
        out = {}
        for key, value in element.attrib.items():
            if key in KNOWLEDGE_BOOLEANS:
                out[key] = value == "true"
            elif key in KNOWLEDGE_NUMBERS:
                out[key] = float(value) if "." in value else int(value)
            else:
                out[key] = value
        return out

    def listed(entry, key, items):
        if items:
            entry[key] = items

    def conditions(element):
        out = []
        for child in element:
            if child.tag == "condition":
                out.append(attributes(child))
            elif child.tag == "filterGroup":
                group = attributes(child)
                listed(group, "conditions", conditions(child))
                out.append(group)
        return out

    if root_element.tag != "ded":
        raise ValueError(f"the root element is <{root_element.tag}>, not <ded>")
    table = {"ded": root_element.get("version"), "designer": root_element.get("designer")}
    table.update({k: v for k, v in attributes(root_element).items() if k not in ("version", "designer")})
    table["properties"] = []
    for element in root_element.findall("properties/property"):
        entry = attributes(element)
        listed(entry, "options", [attributes(o) for o in element.findall("option")])
        table["properties"].append(entry)
    table["views"] = []
    for element in root_element.findall("views/view"):
        entry = attributes(element)
        for key, tag in (("columns", "column"), ("sorts", "sort")):
            listed(entry, key, [attributes(c) for c in element.findall(tag)])
        listed(entry, "filter", conditions(element))
        for key, tag in (("groupOrder", "groupOrder"), ("hiddenGroups", "hiddenGroup"), ("collapsed", "collapsed")):
            listed(entry, key, [attributes(g) for g in element.findall(tag)])
        table["views"].append(entry)
    table["rows"] = []
    for element in root_element.findall("rows/row"):
        entry = attributes(element)
        cells = []
        for cell_element in element.findall("cell"):
            cell = attributes(cell_element)
            listed(cell, "options", [attributes(i) for i in cell_element.findall("item") if "option" in i.attrib])
            listed(cell, "rows", [attributes(i) for i in cell_element.findall("item") if "row" in i.attrib])
            cells.append(cell)
        listed(entry, "cells", cells)
        table["rows"].append(entry)
    return table


def check_knowledge(table) -> list[str]:
    """What reading a knowledge example must find nothing of (knowledge.md, section 7): every id a cell, a view
    setting or the table names is in the file, one property is the title, and no id is used twice."""
    problems = []
    properties = {p["id"]: p for p in table.get("properties", [])}
    options = {o["id"]: p["id"] for p in table.get("properties", []) for o in p.get("options", [])}
    views = {v["id"] for v in table.get("views", [])}
    ids = list(properties) + list(options) + [v["id"] for v in table.get("views", [])] + [r["id"] for r in table.get("rows", [])]
    for duplicate in sorted({i for i in ids if ids.count(i) > 1}):
        problems.append(f"the id {duplicate!r} is used twice")
    if sum(1 for p in properties.values() if p.get("title")) != 1:
        problems.append("the table does not have exactly one title property")
    if "activeView" in table and table["activeView"] not in views:
        problems.append(f"/activeView names no view: {table['activeView']!r}")

    def named(pointer, property_id):
        if property_id not in properties:
            problems.append(f"{pointer} names no property: {property_id!r}")
            return None
        return properties[property_id]

    def option_of(pointer, property_id, option_id):
        if options.get(option_id) != property_id:
            problems.append(f"{pointer} names no option of {property_id!r}: {option_id!r}")

    def filter_entries(pointer, entries):
        for index, entry in enumerate(entries):
            if "conditions" in entry or "match" in entry:
                filter_entries(f"{pointer}/{index}/conditions", entry.get("conditions", []))
            elif named(f"{pointer}/{index}/property", entry["property"]) and "option" in entry:
                option_of(f"{pointer}/{index}/option", entry["property"], entry["option"])

    for v_index, view in enumerate(table.get("views", [])):
        for key in ("columns", "sorts"):
            for index, setting in enumerate(view.get(key, [])):
                named(f"/views/{v_index}/{key}/{index}/property", setting["property"])
        filter_entries(f"/views/{v_index}/filter", view.get("filter", []))
        if "groupBy" in view:
            named(f"/views/{v_index}/groupBy", view["groupBy"])
    for r_index, row in enumerate(table.get("rows", [])):
        for index, cell in enumerate(row.get("cells", [])):
            pointer = f"/rows/{r_index}/cells/{index}"
            if not named(f"{pointer}/property", cell["property"]):
                continue
            if "option" in cell:
                option_of(f"{pointer}/option", cell["property"], cell["option"])
            for i, item in enumerate(cell.get("options", [])):
                option_of(f"{pointer}/options/{i}/option", cell["property"], item["option"])
    return problems


# The Hierarchical Requirement Designer's definition: the reader takes its expressions from these two files.
REQUIREMENT_DESIGNER = repository / "definitions" / "designers" / "hierarchical-requirement"
LIST_ITEM = re.compile(r"[-*+](?:[ \t]|$)")
THEMATIC_BREAK = re.compile(r"^[ \t]*(?:(?:-[ \t]*){3,}|(?:\*[ \t]*){3,}|(?:_[ \t]*){3,})$")
FENCE = re.compile(r"(`{3,}|~{3,})")
HEADING = re.compile(r"(#{1,6})(?:[ \t]|$)")


def common_regex(expression: str, case_insensitive: bool = False):
    """An expression of FBL's common subset (FBL section 2.5) as Python reads it: named groups are written (?P<name>),
    and the classes are ASCII, as RE2's are."""
    return re.compile(expression.replace("(?<", "(?P<"), re.ASCII | (re.IGNORECASE if case_insensitive else 0))


def columns(whitespace: str) -> int:
    """The columns of a run of spaces and tabs, a tab counting four (FBL section 4.8)."""
    return sum(4 if character == "\t" else 1 for character in whitespace)


def without_indentation(line: str, column: int) -> str:
    """A continuation line with the whitespace before `column` taken off; a tab the column cuts into leaves its spaces."""
    at = index = 0
    while index < len(line) and line[index] in " \t" and at < column:
        width = 4 if line[index] == "\t" else 1
        if at + width > column:
            return " " * (at + width - column) + line[index + 1:]
        at, index = at + width, index + 1
    return line[index:]


class Bullet:
    """A list item of the bullets family (FBL section 4.8): its line, its marker's and its content's columns, its text,
    the item it is nested in, and its continuation (the lines before its first nested item, blank lines between them)."""

    def __init__(self, number, marker, content, text, parent):
        self.number, self.marker, self.content, self.text, self.parent = number, marker, content, text, parent
        self.continuation, self.blanks, self.nested = [], [], False

    def add_line(self, number, line):
        if not self.nested:
            self.continuation += self.blanks + [(number, line)]
            self.blanks = []

    def add_blank(self, number):
        if not self.nested and self.continuation:
            self.blanks.append((number, ""))

    def text_of_continuation(self):
        return [(number, without_indentation(line, self.content)) for number, line in self.continuation]


def bullets_of(text: str):
    """Reads a Markdown body's lines into the bullets family's kinds (FBL section 4.8): its list items, its headings (line,
    level, text) and its statements (line, text). Fenced lines and thematic breaks are none of these."""
    lines = re.split(r"\r\n|\n|\r", text.removeprefix("﻿"))
    if lines and lines[-1] == "":
        lines.pop()
    items, headings, statements, open_items, fence = [], [], [], [], None
    for number, line in enumerate(lines, start=1):
        rest = line.lstrip(" \t")
        if fence:  # (character, length, the item it belongs to or None)
            if re.fullmatch(re.escape(fence[0]) + "{%d,}[ \t]*" % fence[1], rest):
                fence, owner = None, fence[2]
            else:
                owner = fence[2]
            if owner:
                owner.add_line(number, line)
            continue
        if not rest:
            if open_items:
                open_items[-1].add_blank(number)
            continue
        indentation = columns(line[:len(line) - len(rest)])
        while open_items and open_items[-1].marker >= indentation:
            open_items.pop()
        if LIST_ITEM.match(rest) and not THEMATIC_BREAK.match(line):
            after = rest[1:]
            item_text = after.lstrip(" \t")
            content = indentation + 1 + columns(after[:len(after) - len(item_text)]) if item_text else indentation + 2
            parent = open_items[-1] if open_items else None
            if parent:
                parent.nested = True
            item = Bullet(number, indentation, content, item_text, parent)
            items.append(item)
            open_items.append(item)
            continue
        opens = FENCE.match(rest)
        if open_items:
            open_items[-1].add_line(number, line)
            if opens:
                fence = (opens.group(1)[0], len(opens.group(1)), open_items[-1])
            continue
        heading = HEADING.match(rest) if indentation <= 3 else None
        if heading:
            title = re.sub(r"(?:^|[ \t]+)#+$", "", rest[len(heading.group(1)):].strip(" \t")).strip(" \t")
            headings.append((number, len(heading.group(1)), title))
        elif opens:
            fence = (opens.group(1)[0], len(opens.group(1)), None)
        elif not THEMATIC_BREAK.match(line):
            statements.append((number, line))
    return items, headings, statements, len(lines)


def requirements_from_markdown(text: str):
    """Reads a requirement document (hierarchical-requirement.md) through the rules of its binding,
    hierarchical-requirement.fbl#markdown, into the JSON form hierarchical-requirement.schema.json describes, and returns
    it with what reading it reports, each a problem at its line (contracts/requirement-document.md, What reading
    reports). The mentions are found by the patterns of hierarchical-requirement.des. Raises when line 1 is no envelope."""
    document = dict(definition_from_markdown(text))
    binding = json.loads(REQUIREMENT_DESIGNER.with_suffix(".fbl").read_text(encoding="utf-8"))["bindings"]["markdown"]
    types = json.loads(REQUIREMENT_DESIGNER.with_suffix(".des").read_text(encoding="utf-8"))["metamodel"]["types"]
    rules = {rule["name"]: rule for rule in binding["elements"]}

    def rule_regex(name):
        return common_regex(rules[name]["line"], rules[name].get("caseInsensitive", False))

    def word_regex(rule, attribute):
        return common_regex(rules[rule]["attributes"][attribute]["word"])

    def mentions_of(type_name, attribute):
        return common_regex(types[type_name]["attributes"][attribute]["mentions"]["pattern"])

    items, headings, statements, line_count = bullets_of(text)
    sections = {}
    for section in binding["sections"]:
        heading_regex = common_regex(section["heading"], section.get("caseInsensitive", False))
        first = next((h for h in headings if heading_regex.search(h[2])), None)
        if first:
            end = next((number for number, level, _ in headings if number > first[0] and level <= first[1]), line_count + 1)
            sections[section["name"]] = (first[0], end)

    def stands_in(item, name):
        return name in sections and sections[name][0] < item.number < sections[name][1]

    for number, line in statements:
        marks = rule_regex("marks").search(line)
        if marks:
            document.update({k: v for k, v in marks.groupdict().items() if v is not None})
            break
    document["items"], document["assessments"] = [], []
    problems, read, not_looked_into, ids, mentions = [], {}, set(), {}, []

    def words(group):
        return re.findall(r'"[^"]*"|\S+', group or "")

    def description(item):
        lines = item.text_of_continuation()
        return "\n".join(line for _, line in lines), [number for number, _ in lines]

    for item in items:
        if item.parent in not_looked_into or not (stands_in(item, "requirements") or stands_in(item, "assessments")):
            not_looked_into.add(item)
            continue
        if stands_in(item, "requirements"):
            match, kind = rule_regex("item").search(item.text), "Item"
            if not match:
                match, kind = rule_regex("requirement").search(item.text), "Requirement"
            if not match:
                problems.append(f"line {item.number}: a bullet under Requirements that is neither an item nor a requirement (std.unreadableEntry): {item.text!r}")
                not_looked_into.add(item)
                continue
            rule = "item" if kind == "Item" else "requirement"
            entry = {"id": match.group("id"), "title": match.group("title")}
            text_of, lines_of = description(item)
            if text_of:
                entry["description"] = text_of
                mentions.append((mentions_of(kind, "description"), text_of, lines_of, False))
            group = words(match.group("words"))
            tags = [m.group("value") for m in (word_regex(rule, "tags").match(w) for w in group) if m]
            if tags:
                entry["tags"] = tags
            if kind == "Requirement":
                for attribute in ("category", "state"):
                    value = next((m.group("value") for m in (word_regex(rule, attribute).match(w) for w in group) if m), None)
                    if value is not None:
                        entry[attribute] = value
            else:
                entry.update({"requirements": [], "items": []})
            parent = read.get(item.parent)
            read[item] = (kind, entry, parent)
            if not entry["id"].endswith("-NEW"):  # the placeholder is std.missingId, which is no failure
                if entry["id"] in ids:
                    problems.append(f"line {item.number}: {entry['id']} is the number of the entry on line {ids[entry['id']]} too (std.duplicateId)")
                else:
                    ids[entry["id"]] = item.number
            if not entry.get("title", "").strip():
                problems.append(f"line {item.number}: {entry['id']} has no title (std.required)")
            if parent is None and kind == "Requirement":
                problems.append(f"line {item.number}: {entry['id']} stands at the top level, where a requirement stands in an item (std.containment)")
            elif parent is not None and parent[0] == "Requirement":
                problems.append(f"line {item.number}: {entry['id']} is nested under the requirement {parent[1]['id']}, which holds nothing (std.containment)")
            elif parent is None:
                document["items"].append(entry)
                entry["placed"] = True
            elif parent[1].get("placed"):
                parent[1]["requirements" if kind == "Requirement" else "items"].append(entry)
                entry["placed"] = True
        else:
            match = rule_regex("assessment").search(item.text)
            if not match:
                problems.append(f"line {item.number}: a bullet under Assessments in no known form (std.unreadableEntry): {item.text!r}")
                not_looked_into.add(item)
                continue
            entry = {"kind": match.group("kind").lower(), "about": match.group("about"), "text": match.group("text"), "resolved": (match.group("done") or " ").lower() == "x"}
            text_of, lines_of = description(item)
            if text_of:
                entry["detail"] = text_of
                mentions.append((mentions_of("Assessment", "detail"), text_of, lines_of, False))
            mentions.append((mentions_of("Assessment", "text"), entry["text"], [item.number], False))
            mentions.append((mentions_of("Assessment", "about"), entry["about"], [item.number], True))
            document["assessments"].append(entry)
    for pattern, value, lines_of, about in mentions:  # once every entry is read, so that a mention may name one after it
        for match in pattern.finditer(value):
            if match.group("id") is not None and match.group("id") not in ids:
                line = lines_of[min(value.count("\n", 0, match.start()), len(lines_of) - 1)]
                if about:
                    problems.append(f"line {line}: an assessment about {match.group('id')}, which names no item or requirement (std.mentions)")
                else:
                    problems.append(f"line {line}: [{match.group('id')}] names no item or requirement (std.mentions)")

    def without_marks(entries):
        for entry in entries:
            entry.pop("placed", None)
            without_marks(entry.get("requirements", []))
            without_marks(entry.get("items", []))

    without_marks(document["items"])
    problems.sort(key=lambda problem: int(problem.split(":", 1)[0].removeprefix("line ")))
    return document, problems


class DesignerTypes:
    """The designer type specifications by origin (`language.origin`), for the reading of a bullets fixture: the
    typeMap and the attribute types of DESL sections 4.2 to 4.4 and 5.2."""

    specifications = None

    @classmethod
    def of(cls, origin):
        if cls.specifications is None:
            cls.specifications = {}
            for path in sorted(repository.glob("definitions/**/*.des")) + sorted(root.glob("**/*.des")):
                if "refused" in path.parts or "legacy" in path.parts:
                    continue
                try:
                    document = json.loads(path.read_text(encoding="utf-8"))
                except ValueError:
                    continue
                cls.specifications.setdefault(document.get("language", {}).get("origin"), document)
        return cls.specifications.get(origin)


def bullets_reading_of_fixture(path: Path, fixture, binding):
    """What a fixture's input reads as through a binding of the bullets family: a body, or a registration that names
    one (FBL section 8), read with the specification of the registration's origin, or of the first origin the binding
    claims. A body that is no UTF-8, or whose required header is missing (FBL section 5.6), is unreadable."""
    input_path = path.parent / fixture["input"]
    origin = (binding.get("claims", {}).get("origins") or [None])[0]
    if input_path.suffix == ".adp":
        registration, problem = parse_registration(input_path.read_bytes())
        if problem:
            raise ReadingProblem(f"the registration does not parse: {problem}")
        origin = registration["origin"]
        input_path = input_path.parent / registration["body"] if "body" in registration else next(
            (input_path.with_suffix(e) for e in binding.get("claims", {}).get("extensions", []) if input_path.with_suffix(e).is_file()), input_path)
    try:
        text = input_path.read_bytes().decode("utf-8").removeprefix("\ufeff")
    except UnicodeDecodeError as error:
        raise ReadingProblem(f"the body is unreadable: it is no UTF-8 ({error.reason} at byte {error.start})")
    header = binding.get("header", {})
    if header.get("required") and not common_regex(header["line"]).search(re.split(r"\r\n|\n|\r", text, maxsplit=1)[0]):
        raise ReadingProblem("the body is unreadable: line 1 is not the header the binding requires")
    return BulletsModel(binding, text, DesignerTypes.of(origin) or ToolTypes.of(origin))


class BulletsModel:
    """What reading a Markdown body through a binding of the bullets family gives (FBL section 4.8), for the reading
    check: the statements matched by the rules without `within`, and the list items under the binding's sections, each
    matched by the first rule in the binding's order that names its section and whose line matches (section 5.1), with
    its id (section 5.3), its parent (section 5.5) and its attributes: a group's text, a word slot's values (4.6), the
    continuation (4.8), through a map and a default (5.2), and as the specification's attribute types read them (DESL
    4.2 to 4.4). A rule whose type the specification maps as the document gives the document's attributes, the first
    value read of each; one mapped as unreadable gives no element, and the items nested in it are not looked into."""

    def __init__(self, binding, text, specification):
        self.binding, self.specification = binding, specification or {}
        self.desl = "desl" in self.specification
        self.elements, self.document, self.findings, self.stored_ids, self.unreadable = [], {}, [], set(), []
        self.read(text)

    def mapped(self, type_name):
        if not self.desl:  # a diagram type's specification (DISL section 11.2)
            return self.specification.get("persistence", {}).get("typeMap", {}).get(type_name, {}).get("as")
        return self.specification.get("persistence", {}).get("typeMap", {}).get(type_name, {}).get("as")

    def typed(self, type_name, attribute, value):
        """A value read, as the specification's attribute type reads it: a bool, a number, an enumeration's key."""
        metamodel = self.specification.get("metamodel", {})
        declared = (metamodel.get("document", {}).get("attributes", {}) if self.mapped(type_name) == "document"
                    else metamodel.get("types", {}).get(type_name, {}).get("attributes", {})).get(attribute, {})
        kind = declared.get("type")
        if isinstance(value, list):
            return [self.typed_one(kind, v) for v in value]
        return self.typed_one(kind, value)

    def typed_one(self, kind, value):
        if not isinstance(value, str):
            return value
        if kind == "bool":
            return {"true": True, "false": False}.get(value.lower(), value)
        if kind == "int" and re.fullmatch(r"[-+]?\d+", value):
            return int(value)
        enum = self.specification.get("metamodel", {}).get("enums", {}).get(kind)
        if enum:
            for key, entry in enum.get("values", {}).items():
                if entry.get("value", key).lower() == value.lower():
                    return key
        return value

    def read(self, text):
        items, headings, statements, line_count = bullets_of(text)
        sections = {}
        for section in self.binding.get("sections", []):
            heading_regex = common_regex(section["heading"], section.get("caseInsensitive", False))
            first = next((h for h in headings if heading_regex.search(h[2])), None)
            if first:
                end = next((number for number, level, _ in headings if number > first[0] and level <= first[1]), line_count + 1)
                sections[section["name"]] = (first[0], end)
        rules = self.binding.get("elements", [])
        statement_rules = [rule for rule in rules if not rule.get("within")]
        for number, line in statements:
            for rule in statement_rules:
                match = common_regex(rule["line"], rule.get("caseInsensitive", False)).search(line)
                if match:
                    self.take(rule, match, None, number, None)
                    break
        not_looked_into, by_item = set(), {}
        for item in items:
            if item.parent in not_looked_into:
                not_looked_into.add(item)
                continue
            names = [name for name, (start, end) in sections.items() if start < item.number < end]
            for rule in rules:
                if not set(rule.get("within", [])) & set(names):
                    continue
                match = common_regex(rule["line"], rule.get("caseInsensitive", False)).search(item.text)
                if not match:
                    continue
                if self.mapped(rule["type"]) == "unreadable":
                    not_looked_into.add(item)
                    self.unreadable.append((item.number, item.text))
                else:
                    element = self.take(rule, match, item, item.number, by_item)
                    if element is not None:
                        by_item[item] = element
                break
            else:  # an item no rule matches is kept as written, and the items nested in it are not read (FBL 4.8)
                not_looked_into.add(item)

    def take(self, rule, match, item, number, by_item):
        attributes = {}
        for name, attribute in rule.get("attributes", {}).items():
            if attribute.get("continuation"):
                value = "\n".join(line for _, line in item.text_of_continuation()) if item is not None else ""
            elif "word" in attribute:
                word = common_regex(attribute["word"], rule.get("caseInsensitive", False))
                found = [m.group("value") for m in (word.match(w) for w in re.findall(r'"[^"]*"|\S+', match.group(attribute["group"]) or "")) if m]
                many = self.many(rule["type"], name)
                value = found if many else (found[0] if found else None)
            elif "group" in attribute:
                value = match.group(attribute["group"])
            elif "value" in attribute:  # a constant the rule gives every element it reads (FBL section 5.2)
                value = attribute["value"]
            else:
                continue
            if isinstance(value, str) and "map" in attribute:
                folded = {k.lower(): v for k, v in attribute["map"].items()} if rule.get("caseInsensitive") else attribute["map"]
                value = folded.get(value.lower() if rule.get("caseInsensitive") else value, value)
            if value is None and "default" in attribute:
                value = attribute["default"]
            if value is not None:
                attributes[name] = self.typed(rule["type"], name, value) if self.desl else (
                    Values(value) if isinstance(value, list) else Values([value]) if isinstance(value, str) else value)
        for name, default in self.defaults(rule["type"]).items():
            attributes.setdefault(name, default)
        if self.mapped(rule["type"]) == "document":
            for name, value in attributes.items():
                self.document.setdefault(name, value)
            return None
        element_id = match.group(rule["id"]["from"]["group"]) if "from" in rule.get("id", {}) else None
        counter = self.specification.get("persistence", {}).get("ids", {}).get("types", {}).get(rule["type"], {})
        if element_id is not None and counter.get("strategy") == "counter" and element_id == counter.get("prefix", "") + counter.get("placeholder", "\0"):
            element_id = None  # a placeholder is no id: the element is numbered with the next write (DESL section 5.3.5)
        if element_id is not None:
            self.stored_ids.add(element_id)
        parent_rules = rule.get("parent", {}).get("rules", [])
        parent, ancestor = None, item.parent if item is not None else None
        while ancestor is not None and parent_rules:
            candidate = by_item.get(ancestor)
            if candidate is not None and candidate["rule"]["name"] in parent_rules:
                parent = candidate
                break
            ancestor = ancestor.parent
        element = {"kind": "element", "rule": rule, "id": element_id, "parent": parent, "attributes": attributes, "line": number}
        self.elements.append(element)
        return element

    def defaults(self, type_name):
        """The defaults the specification declares for the type's attributes: an attribute without a stored value
        reads as its default (DESL section 4.3, DISL section 4.5)."""
        if self.desl:
            declared = self.specification.get("metamodel", {}).get("types", {}).get(type_name, {}).get("attributes", {})
        else:
            tool = ToolType(self.specification)
            kind, _, target = tool.mapped(type_name)
            declared = tool.metamodel.get("relations" if kind == "relation" else "types", {}).get(target, {}).get("attributes", {}) if target else {}
        return {name: entry["default"] for name, entry in declared.items() if isinstance(entry, dict) and "default" in entry}

    def many(self, type_name, attribute):
        declared = self.specification.get("metamodel", {}).get("types", {}).get(type_name, {}).get("attributes", {}).get(attribute)
        if not self.desl:
            return True  # without a designer type's specification, a word slot's values are compared as Values
        return bool(declared and declared.get("many"))


# The post-incident review designer's definition: the review reader reads through these two files.
REVIEW_DESIGNER = repository / "definitions" / "designers" / "post-incident-review"
REVIEW_LISTS = {"Entry": "entries", "Factor": "factors", "Action": "actions"}


def reviews_from_markdown(text: str):
    """Reads a post-incident review (post-incident-review.md, The file) through its binding,
    post-incident-review.fbl#markdown, with the BulletsModel the reading check uses, into the JSON form
    post-incident-review.schema.json describes, and returns it with what reading it reports, each a problem at its
    line: an item in no known form (std.unreadableEntry), a number given twice (std.duplicateId) and a mention that
    names nothing (std.mentions). The specification's own constraints (pir.*) are a host's to evaluate and are not
    reported here. Raises when line 1 is no envelope."""
    document = dict(definition_from_markdown(text))
    binding = json.loads(REVIEW_DESIGNER.with_suffix(".fbl").read_text(encoding="utf-8"))["bindings"]["markdown"]
    specification = json.loads(REVIEW_DESIGNER.with_suffix(".des").read_text(encoding="utf-8"))
    types = specification["metamodel"]["types"]
    model = BulletsModel(binding, text, specification)
    document.update(model.document)
    for name in REVIEW_LISTS.values():
        document[name] = []
    document["categories"] = []
    problems = [f"line {number}: an item in no known form (std.unreadableEntry): {item!r}" for number, item in model.unreadable]
    ids, mentions = {}, []
    for element in model.elements:
        type_name, attributes = element["rule"]["type"], element["attributes"]
        if type_name == "Category":
            document["categories"].append(attributes["name"])
            continue
        entry = {"id": element["id"] or f"line/{element['line']}"}
        for name, value in attributes.items():
            if value in ("", []) and name != "text":
                continue
            entry[name] = value
            mentions_of = types[type_name]["attributes"].get(name, {}).get("mentions")
            for one in (value if isinstance(value, list) else [value]) if mentions_of else []:
                mentions.append((common_regex(mentions_of["pattern"]), one, element["line"]))
        document[REVIEW_LISTS[type_name]].append(entry)
        if element["id"] is not None:
            if element["id"] in ids:
                problems.append(f"line {element['line']}: {element['id']} is the number of the item on line {ids[element['id']]} too (std.duplicateId)")
            else:
                ids[element["id"]] = element["line"]
    for pattern, value, line in mentions:  # once every item is read, so that a mention may name one after it
        for match in pattern.finditer(value):
            if match.group("id") is not None and match.group("id") not in ids:
                problems.append(f"line {line}: {match.group('id')} names no entry, factor or action (std.mentions)")
    problems.sort(key=lambda problem: int(problem.split(":", 1)[0].removeprefix("line ")))
    return document, problems


QUEUE_DESIGNER = repository / "definitions" / "designers" / "prompt-queue"
TITLE = re.compile(r"^ {0,3}# +(?P<title>.*?)(?: +#+)? *$")


def queues_from_markdown(text: str):
    """Reads a prompt queue (prompt-queue.md, The file) through its binding, prompt-queue.fbl#markdown, with the
    BulletsModel the reading check uses, into the JSON form prompt-queue.schema.json describes, and returns it with
    what reading it reports, each a problem at its line: an item under Prompts in no known form (std.unreadableEntry).
    The title, which the binding leaves unbound, is the first heading of level 1. A prompt is what FBL reads of it, up
    to its own first list item (prompt-queue.md, What FBL reads of a prompt). Raises when line 1 is no envelope."""
    document = dict(definition_from_markdown(text))
    binding = json.loads(QUEUE_DESIGNER.with_suffix(".fbl").read_text(encoding="utf-8"))["bindings"]["markdown"]
    specification = json.loads(QUEUE_DESIGNER.with_suffix(".des").read_text(encoding="utf-8"))
    model = BulletsModel(binding, text, specification)
    for line in text.split("\n"):
        if match := TITLE.match(line.removesuffix("\r")):
            document["title"] = match.group("title")
            break
    document.update({name: value for name, value in model.document.items() if value not in ("", None)})
    document["entries"] = []
    for element in model.elements:
        if element["rule"]["type"] != "Entry":
            continue
        attributes = element["attributes"]
        state = "processed" if attributes.get("done") else "processing" if attributes.get("processing") else "prepared"
        kind = re.sub(r"\\(.)", r"\1", attributes.get("type") or "")
        document["entries"].append({"state": state, "type": kind, "prompt": attributes.get("prompt") or ""})
    problems = [f"line {number}: an item under Prompts in no known form (std.unreadableEntry): {item!r}" for number, item in model.unreadable]
    return document, problems


BLOCK_LINE = re.compile(r"^[A-Za-z_][A-Za-z0-9_.-]*:$")


def parse_registration(data: bytes):
    """Parses an .adp registration's line form (FBL section 8.1) into $defs/Registration, or returns a problem. Every
    block besides layout: and identities: is read into `blocks`, declared or not, since no binding is at hand."""
    text = data.decode("utf-8").removeprefix("﻿")
    lines = text.splitlines()
    if not lines or not lines[0].strip():
        return None, "line 1 must name the origin"
    registration = {"origin": lines[0].strip()}
    block = None  # the block being read; "" after the blocks, where what is not a block is kept unbound
    for number, line in enumerate(lines[1:], start=2):
        if not line.strip():
            continue
        if block and line[:1] in (" ", "\t"):
            key, separator, value = line.strip().rpartition(": ")
            if not separator:
                return None, f"line {number}: expected '<key>: <value>' in the {block} block"
            if block == "layout":
                try:
                    x, y = (float(part) for part in value.split())
                except ValueError:
                    return None, f"line {number}: expected '<id>: <x> <y>'"
                registration["layout"][key] = {"x": x, "y": y}
            elif block == "identities":
                registration["identities"][key] = value
            else:
                registration["blocks"][block][key] = value
            continue
        if BLOCK_LINE.match(line):  # layout:, identities: or (FBL 0.7) a block a binding declares, or one nobody does
            block = line[:-1]
            if block in ("layout", "identities"):
                registration[block] = {}
            else:
                registration.setdefault("blocks", {})[block] = {}
            continue
        if block is not None:
            block = ""  # anything after the blocks that is neither a block nor an entry is unbound (FBL section 8.1)
            continue
        key, separator, value = line.partition(": ")
        if not separator:
            return None, f"line {number}: expected a '<key>: <value>' header"
        if key in ("body", "view", "resource"):
            registration[key] = value
        else:
            registration.setdefault("headers", {})[key] = value
    return registration, None


def apply_splices(document: bytes, splices):
    """Applies a step's splices (UTF-8 byte offsets into the document before the step). Returns the result, the
    document the inverse splices give back, and a problem, if any."""
    ordered = sorted(splices, key=lambda splice: (splice["start"], splice["end"]))
    previous_end = 0
    for splice in ordered:
        if splice["start"] > splice["end"] or splice["end"] > len(document):
            return None, None, f"splice {splice['start']}..{splice['end']} is outside the document"
        if splice["start"] < previous_end:
            return None, None, f"splice {splice['start']}..{splice['end']} overlaps the one before it"
        previous_end = splice["end"]
    result, inverses, delta = document, [], 0
    for splice in ordered:
        text = splice["text"].encode("utf-8")
        replaced = document[splice["start"]:splice["end"]]
        start = splice["start"] + delta
        result = result[:start] + text + result[start + len(replaced):]
        inverses.append((start, start + len(text), replaced))
        delta += len(text) - len(replaced)
    restored = result
    for start, end, replaced in reversed(inverses):
        restored = restored[:start] + replaced + restored[end:]
    return result, restored, None


def first_difference(a: bytes, b: bytes) -> int:
    return next((i for i, (x, y) in enumerate(zip(a, b)) if x != y), min(len(a), len(b)))


def splice_changes(document: bytes, splices):
    """What each splice replaces and with what, in the order of their offsets."""
    ordered = sorted(splices, key=lambda splice: (splice["start"], splice["end"]))
    return [(document[splice["start"]:splice["end"]], splice["text"].encode("utf-8")) for splice in ordered]


def blocks_outside_history(folder: Path, reference: str) -> set[str]:
    """The registration blocks a fixture's binding declares with history: false (FBL 0.7, sections 7.1, 8.1)."""
    file, _, name = reference.partition("#")
    try:
        binding = json.loads((folder / file).read_text(encoding="utf-8"))["bindings"][name]
    except (OSError, ValueError, KeyError):
        return set()
    blocks = binding.get("registration", {}).get("blocks", {})
    return {block for block, settings in blocks.items() if settings.get("history") is False}


def fixture_binding(folder: Path, reference: str):
    """The binding a fixture names, or None when it cannot be read."""
    file, _, name = reference.partition("#")
    try:
        return json.loads((folder / file).read_text(encoding="utf-8"))["bindings"][name]
    except (OSError, ValueError, KeyError):
        return None


def template_key(base: str) -> str:
    """The `{key}` of a template (FBL section 13): the base name with every character outside ASCII letters, digits
    and `_` replaced by `_`, leading and trailing `_` removed, `_` prefixed before a leading digit, `untitled` for
    nothing."""
    key = re.sub(r"[^A-Za-z0-9_]", "_", base).strip("_")
    if key[:1].isdigit():
        key = "_" + key
    return key or "untitled"


def write_template(text: str, name: str) -> tuple[str | None, str | None]:
    """Writes a binding's template for a new file of that name (FBL section 13, step 2), or returns a problem. Only
    the placeholders are replaced; `{` and `}` that form none are literal. A `{newid:<rule>}` depends on an id
    strategy no fixture can state."""
    base = name.rpartition(".")[0] or name
    key = template_key(base)
    values = {"name": name, "base": base, "key": key, "key:lower": key.lower()}  # FBL 0.10: {key:lower}
    written, position = [], 0
    for placeholder in re.finditer(r"\{(name|base|key|key:lower|newid:[^{}]*)\}", text):
        if placeholder.group(1).startswith("newid:"):
            return None, f"the template holds {placeholder.group(0)}, whose id a fixture cannot state"
        written.append(text[position:placeholder.start()])
        written.append(values[placeholder.group(1)])
        position = placeholder.end()
    written.append(text[position:])
    return "".join(written), None


def check_template(folder: Path, fixture) -> str | None:
    """FBL 0.10, section 15.3: a fixture's `template` says that its input is the new document the binding's template
    gives for that file name and origin; the template is written so and compared with the input byte for byte."""
    binding = fixture_binding(folder, fixture["binding"])
    if binding is None:
        return f"its binding {fixture['binding']} cannot be read"
    origin = fixture["template"]["origin"]
    if origin not in binding.get("claims", {}).get("origins", []):
        return f"its template names the origin {origin!r}, which the binding does not claim"
    template = binding.get("template")
    if template is None:
        return "its binding has no template"
    written, problem = write_template(template.get("byOrigin", {}).get(origin, template["text"]), fixture["template"]["name"])
    if problem:
        return problem
    expected = written.encode("utf-8")
    document = (folder / fixture["input"]).read_bytes()
    if document != expected:
        return f"the input is not the template the binding writes for {fixture['template']['name']!r} as {origin}, first at byte {first_difference(document, expected)}"
    return None


def replay_fixture(path: Path, fixture) -> str | None:
    """Replays a fixture's steps (FBL section 15.3) and returns the first problem, if any. The document is the input
    and (FBL 0.10) every file beside it that a step's splices name in `file`, by that name: each file's splices turn
    its bytes before the step into those `expectFiles` gives, and an undo or a redo is checked over all of them."""
    folder = path.parent
    if fixture_binding(folder, fixture["binding"]) is None:
        # Without this a binding path that names no file passed silently: nothing below reads the binding unless the
        # fixture has a template or a refusal, so the databricks-* fixtures named one '..' too many unnoticed.
        return f"its binding {fixture['binding']} names no binding that can be read"
    if "template" in fixture and (problem := check_template(folder, fixture)):
        return problem
    beside = (folder / fixture["input"]).parent
    files = {None: (folder / fixture["input"]).read_bytes()}  # None: the input; otherwise a file beside it
    outside = blocks_outside_history(folder, fixture["binding"])
    # (before, after, changes, crossed, operations) of each edit that can be undone, and of each that can be redone:
    # before and after hold every file; changes the input's; crossed: a write outside the history (FBL 0.7, section
    # 7.1) came after it, so its undo is compared by what it changes in the input, not by bytes; operations: the
    # operations its splices are named by, which its undo and redo are listed under (section 15.3)
    done, undone = [], []
    for index, step in enumerate(fixture["steps"], start=1):
        expected_files = step.get("expectFiles", {})
        named = {splice["file"] for splice in step["splices"] if "file" in splice} | set(expected_files)
        for name in sorted(named - set(files)):
            try:
                files[name] = (beside / name).read_bytes()
            except OSError:
                return f"step {index}: the file {name!r} is not beside the input"
        for name in sorted(named - set(expected_files)):
            return f"step {index}: its splices write {name!r}, and expectFiles does not give that file's bytes after the step"
        before_step = dict(files)
        after_step = {}
        for name, document in files.items():
            splices = [splice for splice in step["splices"] if splice.get("file") == name]
            result, restored, problem = apply_splices(document, splices)
            where = "" if name is None else f" in {name!r}"
            if problem:
                return f"step {index}: {problem}{where}"
            if name is None and "expectFile" in step:
                expected = (folder / step["expectFile"]).read_bytes()
            elif name is None and "expect" in step:
                expected = step["expect"].encode("utf-8")
            elif name is None:
                expected = document
            else:
                expected = expected_files.get(name, document.decode("utf-8")).encode("utf-8")
            if result != expected:
                return f"step {index}: the splices give a different document{where}, first at byte {first_difference(result, expected)}"
            if restored != document:
                return f"step {index}: the inverse splices do not restore the document before the step{where}"
            after_step[name] = result
        document, result = before_step, after_step
        edit = step.get("edit", {})
        changes_of_edit = edit if isinstance(edit, list) else [edit]  # FBL 0.7: one transaction's changes
        changes = splice_changes(before_step[None], [splice for splice in step["splices"] if "file" not in splice])
        operations = {splice["operation"] for splice in step["splices"]}
        if step.get("undo") or step.get("redo"):
            # An undo lists the inverse splices under the operation of the splice each inverts, and a redo the edit's own
            # (section 15.3); a snapshot's one splice is under the operation of the edit's first (section 7.1).
            stack = done if step.get("undo") else undone
            if stack and not operations <= stack[-1][4]:
                named_operations = ", ".join(sorted(operations - stack[-1][4]))
                return f"step {index}: the {'undo' if step.get('undo') else 'redo'} names an operation the edit it replays has not: {named_operations}"
        if step.get("undo"):
            if not done:
                return f"step {index}: nothing to undo"
            before, after, edit_changes, crossed, edit_operations = done.pop()
            if crossed and (changes != [(new, old) for old, new in edit_changes] or not same_beside(document, after) or not same_beside(result, before)):
                return f"step {index}: the undo does not put back what the undone edit changed"
            if not crossed and (not same_files(document, after) or not same_files(result, before)):
                return f"step {index}: the undo does not return the document the undone edit started from"
            undone.append((before, after, edit_changes, crossed, edit_operations))
        elif step.get("redo"):
            if not undone:
                return f"step {index}: nothing to redo"
            before, after, edit_changes, crossed, edit_operations = undone.pop()
            if crossed and (changes != edit_changes or not same_beside(document, before) or not same_beside(result, after)):
                return f"step {index}: the redo does not make the changes the edit made"
            if not crossed and (not same_files(document, before) or not same_files(result, after)):
                return f"step {index}: the redo does not return the document the edit produced"
            done.append((before, after, edit_changes, crossed, edit_operations))
        elif step.get("refused") or any("save" in change for change in changes_of_edit):
            if not same_files(result, document):
                return f"step {index}: a refused edit or a save without change must leave the document as it is"
        elif all(change.get("setting", {}).get("block") in outside for change in changes_of_edit):  # no step of the history: undo and redo pass it by
            done = [(before, after, edit_changes, True, edit_operations) for before, after, edit_changes, _, edit_operations in done]
            undone = [(before, after, edit_changes, True, edit_operations) for before, after, edit_changes, _, edit_operations in undone]
        else:
            done.append((document, result, changes, False, operations))
            undone.clear()
        files = result
    return None


def same_files(a: dict, b: dict) -> bool:
    """Whether two states of a fixture's files hold the same bytes; a file one of them has not read yet is as it is
    beside the input in the other, since only a step's splices change a file."""
    return all(a.get(name, b[name]) == b[name] for name in b) and all(b.get(name, a[name]) == a[name] for name in a)


def same_beside(a: dict, b: dict) -> bool:
    """Whether two states of a fixture's files hold the same bytes in every file beside the input."""
    return same_files({name: data for name, data in a.items() if name is not None}, {name: data for name, data in b.items() if name is not None})


# ---------------------------------------------------------------------------------------------- the reading check
# FBL 0.11 (spec 066, research R20): a fixture whose binding is of the grammar family is read here as a host reads it,
# with Python Lark under the binding's grammar, and what it reads is compared with the fixture's `read`. It plans no
# edit; the splices stay checked by replay_fixture.

GRAMMAR_FINDINGS = {"fbl.unparsed-text", "fbl.unclosed-block", "fbl.unmatched-close", "fbl.unclosed-comment",
                    "fbl.duplicate-key", "fbl.stale-view-data"}


class ReadingProblem(Exception):
    """A binding, grammar or expression the reading check cannot read: the fixture fails with its message."""


class CelError(Exception):
    """An expression that has no value for this entry, such as a missing key; in a `when` it does not hold."""


class UnusedLexer(Lexer):
    """The lexer Lark is given for the reading check, which feeds the parser tokens it lexes itself."""

    def __init__(self, lexer_conf):
        self.lexer_conf = lexer_conf

    def lex(self, lexer_state, parser_state):
        raise ReadingProblem("the reading check lexes the body itself")


class GrammarTerminals:
    """The lexing rule of ATD section 3.6 over a built grammar, which is Lark's contextual lexer's. Of the candidates, a
    string terminal that a pattern terminal of the same priority matches whole is that pattern's keyword, and is not
    tried alone unless it has a flag the pattern lacks; the others are tried by priority, then the longest text they
    can match, then the length of their pattern, then their name, and the first that matches wins. When that is a
    pattern whose match is spelled as one of its keywords (in any case, for a keyword with `i`), the token is the
    keyword's."""

    def __init__(self, parser):
        self.terminals = {}
        for terminal in parser.terminals:
            pattern = terminal.pattern
            self.terminals[terminal.name] = (re.compile(pattern.to_regexp(), re.ASCII), terminal.priority,
                                             pattern.type == "str", pattern.value, frozenset(pattern.flags),
                                             (-terminal.priority, -pattern.max_width, -len(pattern.value),
                                              terminal.name))
        self.ignored = list(parser.ignore_tokens)
        self.everything = list(self.terminals)
        self.lexers = {}

    def named(self, name_or_text):
        """The terminal a `sync` entry, `nested.open` or `nested.close` names: its name, or the text of an anonymous
        string terminal (FBL section 4.9)."""
        if name_or_text in self.terminals:
            return name_or_text
        for name, (_, _, is_string, value, _, _) in self.terminals.items():
            if is_string and value == name_or_text:
                return name
        raise ReadingProblem(f"`{name_or_text}` names no terminal of the grammar")

    def lexer(self, candidates):
        """The candidates in the order they are tried, and each pattern's keywords (Lark's `_create_unless`)."""
        key = frozenset(candidates)
        if key not in self.lexers:
            ordered = sorted(key, key=lambda name: self.terminals[name][5])
            strings = [name for name in ordered if self.terminals[name][2]]
            keywords, embedded = {}, set()
            for name in ordered:
                pattern, priority, is_string, _, flags, _ = self.terminals[name]
                if is_string:
                    continue
                for string in strings:
                    _, string_priority, _, value, string_flags, _ = self.terminals[string]
                    if string_priority != priority:
                        continue
                    match = re.match(pattern.pattern, value, re.ASCII)
                    if match and match.group(0) == value:
                        keywords.setdefault(name, []).append(string)
                        if string_flags <= flags:
                            embedded.add(string)
            self.lexers[key] = ([name for name in ordered if name not in embedded], keywords)
        return self.lexers[key]

    def token_at(self, text, position, candidates):
        """The (terminal, end) the candidates lex at the position, or None when none of them matches."""
        ordered, keywords = self.lexer(candidates)
        for name in ordered:
            match = self.terminals[name][0].match(text, position)
            if not match or match.end() == position:
                continue
            for keyword in keywords.get(name, ()):
                if self.terminals[keyword][0].fullmatch(match.group(0)):
                    return keyword, match.end()
            return name, match.end()
        return None


class Lines:
    """1-based lines and columns of positions in a text, its line endings being CRLF, LF or a lone CR (FBL 2.6)."""

    def __init__(self, text):
        self.starts = [0] + [m.end() for m in re.finditer(r"\r\n|\n|\r", text)]

    def line(self, position):
        low, high = 0, len(self.starts)
        while high - low > 1:
            middle = (low + high) // 2
            if self.starts[middle] <= position:
                low = middle
            else:
                high = middle
        return low + 1

    def column(self, position):
        return position - self.starts[self.line(position) - 1] + 1


class GrammarCursor:
    """A parser state that a token is fed to only when the parser can take it: a failed feed leaves it as it was."""

    def __init__(self, state):
        self.state = state

    def copy(self):
        return GrammarCursor(self.state.copy(deepcopy_values=False))

    def accepts(self, terminal):
        return terminal in self.state.parse_conf.parse_table.states[self.state.position]

    def candidates(self):
        return [s for s in self.state.parse_conf.parse_table.states[self.state.position] if s.isupper() and s != "$END"]

    def takes(self, terminal):
        """Whether the parser can shift the terminal here (or, for `$END`, accept), found on the parse table alone.
        A feed that fails after its reductions would have run their callbacks on values the cursor shares with its
        copies, and Lark's tree builder extends a left-recursive rule's children in place (FBL 0.12: a `.owm`
        component's segments read twice), so nothing is fed that this does not admit."""
        states, end_state = self.state.parse_conf.states, self.state.parse_conf.end_state
        stack = list(self.state.state_stack)
        while True:
            entry = states[stack[-1]].get(terminal)
            if entry is None:
                return False
            action, argument = entry
            if action is Shift:
                return terminal != "$END"
            size = len(argument.expansion)
            if size:
                del stack[-size:]
            stack.append(states[stack[-1]][argument.origin.name][1])
            if terminal == "$END" and stack[-1] == end_state:
                return True

    def feed(self, token):
        if not self.takes(token.type):
            return False
        attempt = self.state.copy(deepcopy_values=False)
        try:
            attempt.feed_token(token)
        except UnexpectedInput:
            return False
        self.state = attempt
        return True

    def end(self, token):
        """The tree, when the parser can accept here, else None."""
        if not self.takes("$END"):
            return None
        attempt = self.state.copy(deepcopy_values=False)
        try:
            return attempt.feed_token(token, True)
        except UnexpectedInput:
            return None


class GrammarBlock:
    """A block the reader is inside (FBL 0.11, recover.nested): its open token and its last boundary."""

    def __init__(self, token, cursor, position):
        self.token = token
        self.cursor = cursor
        self.position = position


class GrammarReader:
    """Reads a grammar body as FBL section 4.9 says: whole, or with `recover` unit by unit (FBL 0.9) and inside blocks
    (FBL 0.11, `nested`), giving the tree's root, the findings and the blocks left open."""

    def __init__(self, body, folder):
        source = body["grammar"]
        where = folder / "binding.lark"
        if isinstance(source, dict):
            where = folder / source["file"]
            source = where.read_text(encoding="utf-8")
        self.start = body.get("start", "start")
        self.recover = body.get("recover")
        starts = [self.start] + ([self.recover["unit"]] if self.recover else [])
        try:
            # The reading check lexes by ATD section 3.6 itself (GrammarTerminals), so Lark's own lexer is not built:
            # atd-grammar.py --bindings holds the grammar to strict mode, and its collision check is slow.
            self.parser = Lark(source, parser="lalr", lexer=UnusedLexer, start=starts,
                               import_paths=[str(folder)], source_path=str(where), g_regex_flags=re.ASCII,
                               maybe_placeholders=True, propagate_positions=True)
        except Exception as error:  # noqa: BLE001 - a grammar that does not build is atd-grammar.py's to report
            raise ReadingProblem(f"the binding's grammar does not build: {str(error).splitlines()[0]}") from error
        self.lexer = GrammarTerminals(self.parser)
        recover = self.recover or {}
        self.sync = {self.lexer.named(s) for s in recover.get("sync", [])}
        nested = recover.get("nested")
        self.open = self.lexer.named(nested["open"]) if nested else None
        self.close = self.lexer.named(nested["close"]) if nested else None
        self.unclosed = {self.lexer.named(name): end for name, end in recover.get("unclosed", {}).items()}

    def cursor(self, start):
        return GrammarCursor(self.parser.parse_interactive("", start=start).parser_state)

    def token(self, terminal, start, end):
        return Token(terminal, self.text[start:end], start_pos=start, line=self.lines.line(start),
                     column=self.lines.column(start), end_line=self.lines.line(max(start, end - 1)),
                     end_column=self.lines.column(end), end_pos=end)

    def read(self, text):
        self.text, self.lines = text, Lines(text)
        self.findings, self.open_blocks, self.trivia = [], [], []
        if not self.recover:
            tree, position = self.read_unit(0, self.start, whole=True)
            root = tree
        else:
            units, position = [], 0
            while True:
                position = self.pass_trivia(position)
                if position >= len(text):
                    break
                tree, position = self.read_unit(position, self.recover["unit"])
                if tree is not None and not (isinstance(tree, Tree) and tree.data == self.recover["unit"]
                                             and not tree.children):
                    units.append(tree)
            root = Tree(self.start, units)
        for token in self.trivia:
            end = self.unclosed.get(token.type)
            if end is not None and not token.value.endswith(end):
                self.finding("fbl.unclosed-comment", token.start_pos)
        return root

    def finding(self, rule, position):
        self.findings.append({"rule": rule, "line": self.lines.line(position)})

    def pass_trivia(self, position):
        while position < len(self.text):
            found = self.lexer.token_at(self.text, position, self.lexer.ignored)
            if not found:
                break
            self.trivia.append(self.token(found[0], position, found[1]))
            position = found[1]
        return position

    def read_unit(self, start, symbol, whole=False):
        """One unit from `start` (rules 1 and 2 of section 4.9, and FBL 0.11's rules inside blocks): its tree and the
        position after it, or None and the position after the skipped text."""
        cursor = self.cursor(symbol)
        blocks = []
        position = last = skipped = start  # skipped: the end of the last text skipped inside a block (rule 5)
        while True:
            candidates = cursor.candidates() + self.lexer.ignored
            found = self.lexer.token_at(self.text, position, candidates) if position < len(self.text) else None
            if found and found[0] in self.lexer.ignored:
                self.trivia.append(self.token(found[0], position, found[1]))
                position = found[1]
                continue
            if found:
                token = self.token(found[0], position, found[1])
                if cursor.feed(token):
                    if token.type == self.open:
                        blocks.append(GrammarBlock(token, cursor.copy(), token.end_pos))
                    elif token.type == self.close and blocks:
                        blocks.pop()
                    elif token.type in self.sync and blocks:
                        blocks[-1].cursor, blocks[-1].position = cursor.copy(), token.end_pos
                    position = last = token.end_pos
                    continue
            if not whole:  # rule 1: the unit ends after its last token when the parser can accept it there
                tree = cursor.end(self.token("$END", last, last))
                if tree is not None:  # FBL 0.12: text skipped inside a block that the body's end closed is not read again
                    return tree, max(last, skipped)
            if found is None and position < len(self.text) and self.close and not blocks:
                probe = self.lexer.token_at(self.text, position, self.lexer.everything)
                if probe and probe[0] == self.close:  # FBL 0.11, rule 7: skipped alone, and it closes nothing
                    self.finding("fbl.unmatched-close", position)
                    position = probe[1]
                    continue
            if position >= len(self.text) and blocks and self.close_at_end(cursor, blocks, last):
                continue  # FBL 0.11, rule 6
            if whole:
                if position >= len(self.text):
                    tree = cursor.end(self.token("$END", last, last))
                    if tree is not None:
                        return tree, last
                raise ReadingProblem(f"the body does not parse at line {self.lines.line(position)} and the binding "
                                     f"has no `recover`, so it is unreadable (FBL section 7.5)")
            if blocks:  # FBL 0.11, rule 5: skip from the block's last boundary, and read on from there
                block = blocks[-1]
                end = self.skip_end(position, inside=True)
                self.finding("fbl.unparsed-text", position)
                if end <= position and position == block.position:
                    end = found[1] if found else position + 1
                cursor = block.cursor.copy()
                position, last, skipped = end, block.position, end
                continue
            end = self.skip_end(position, inside=False)  # FBL 0.9, rule 2: the unit is skipped
            self.finding("fbl.unparsed-text", position)
            return None, end

    def close_at_end(self, cursor, blocks, last):
        """FBL 0.11, rule 6: the innermost block still open at the end of the body ends there, reported at its open
        token. Returns whether it could be closed."""
        close = self.token(self.close, last, last)
        attempt = cursor.copy()
        if not attempt.feed(close):
            attempt = cursor.copy()
            if not any(attempt.feed(self.token(sync, last, last)) for sync in sorted(self.sync)) or not attempt.feed(close):
                return False
        cursor.state = attempt.state
        block = blocks.pop()
        self.open_blocks.append(block.token)
        self.finding("fbl.unclosed-block", block.token.start_pos)
        return True

    def skip_end(self, stop, inside):
        """Where text skipped from the place reading stopped ends: after the first token of a synchronising terminal,
        lexing with every terminal; inside a block (FBL 0.11) before a close token at the block's own depth when that
        comes first; at the end of the body when neither follows."""
        position, depth = stop, 0
        while position < len(self.text):
            found = self.lexer.token_at(self.text, position, self.lexer.everything)
            if not found:
                position += 1
                continue
            name, end = found
            if inside and name == self.open:
                depth += 1
            elif inside and name == self.close:
                if depth == 0:
                    return position
                depth -= 1
            if name in self.lexer.ignored:
                self.trivia.append(self.token(name, position, end))
            if name in self.sync:
                return end
            position = end
        return position


CEL_TOKEN = re.compile(r"\s*(?:(?P<number>\d+(?:\.\d+)?)|(?P<string>'(?:[^'\\]|\\.)*'|\"(?:[^\"\\]|\\.)*\")"
                       r"|(?P<name>[A-Za-z_][A-Za-z0-9_]*)|(?P<operator>==|!=|<=|>=|&&|\|\||[-+*/%<>!?:.,()\[\]{}]))")


CEL_OPERATORS = {"==": operator.eq, "!=": operator.ne, "<": operator.lt, ">": operator.gt, "<=": operator.le,
                 ">=": operator.ge, "+": operator.add, "-": operator.sub, "*": operator.mul, "/": operator.truediv,
                 "%": operator.mod}


CEL_ESCAPES = {"n": "\n", "t": "\t", "r": "\r", "\\": "\\", "'": "'", '"': '"'}


def cel_unescaped(text):
    """A CEL string literal's text without its quotes, its escapes resolved: `\\uXXXX`, `\\n`, `\\t`, `\\r`, and a
    backslash before any other character standing for that character (FBL 0.12's identity keys need `\\u001f`)."""
    return re.sub(r"\\(u[0-9a-fA-F]{4}|.)", cel_escape, text)


def cel_escape(match):
    """The character one escape of a CEL string literal stands for."""
    escape = match[1]
    return chr(int(escape[1:], 16)) if len(escape) == 5 else CEL_ESCAPES.get(escape, escape)


class Cel:
    """The part of CEL that bindings' `when` and `value` expressions use (FBL section 2.4), enough for the reading
    check: literals, lists, field and index access, has(), size(), string(), int(), double(), the methods matches, startsWith,
    endsWith, contains and lowerAscii, the comparison, arithmetic and logical operators, and the conditional."""

    def __init__(self, source):
        self.source = source
        self.tokens = []
        position = 0
        while position < len(source):
            match = CEL_TOKEN.match(source, position)
            if not match or match.end() == position:
                if source[position:].strip() == "":
                    break
                raise ReadingProblem(f"the expression `{source}` is not read by the reading check at {position}")
            kind = match.lastgroup
            self.tokens.append((kind, match.group(kind)))
            position = match.end()
        self.index = 0
        self.tree = self.conditional()
        if self.index != len(self.tokens):
            raise ReadingProblem(f"the expression `{source}` is not read by the reading check")

    def peek(self, value=None):
        if self.index >= len(self.tokens):
            return None
        token = self.tokens[self.index]
        return token if value is None or token[1] == value else None

    def take(self, value=None):
        token = self.peek(value)
        if token is None:
            raise ReadingProblem(f"the expression `{self.source}` is not read by the reading check")
        self.index += 1
        return token

    def conditional(self):
        condition = self.binary(0)
        if self.peek("?"):
            self.take("?")
            then = self.conditional()
            self.take(":")
            return ("?", condition, then, self.conditional())
        return condition

    LEVELS = [["||"], ["&&"], ["==", "!=", "<", ">", "<=", ">=", "in"], ["+", "-"], ["*", "/", "%"]]

    def binary(self, level):
        if level == len(self.LEVELS):
            return self.unary()
        left = self.binary(level + 1)
        while self.peek() and self.peek()[1] in self.LEVELS[level] and self.peek()[0] in ("operator", "name"):
            operator = self.take()[1]
            left = (operator, left, self.binary(level + 1))
        return left

    def unary(self):
        if self.peek("!"):
            self.take("!")
            return ("!", self.unary())
        if self.peek("-"):
            self.take("-")
            return ("neg", self.unary())
        return self.member()

    def member(self):
        node = self.primary()
        while True:
            if self.peek("."):
                self.take(".")
                name = self.take()[1]
                if self.peek("("):
                    node = ("call", name, [node] + self.arguments())
                else:
                    node = ("field", node, name)
            elif self.peek("["):
                self.take("[")
                index = self.conditional()
                self.take("]")
                node = ("index", node, index)
            else:
                return node

    def arguments(self):
        self.take("(")
        items = []
        while not self.peek(")"):
            items.append(self.conditional())
            if not self.peek(")"):
                self.take(",")
        self.take(")")
        return items

    def primary(self):
        kind, value = self.take()
        if kind == "number":
            return ("literal", float(value) if "." in value else int(value))
        if kind == "string":
            return ("literal", cel_unescaped(value[1:-1]))
        if value == "(":
            node = self.conditional()
            self.take(")")
            return node
        if value == "[":
            items = []
            while not self.peek("]"):
                items.append(self.conditional())
                if not self.peek("]"):
                    self.take(",")
            self.take("]")
            return ("list", items)
        if kind == "name":
            if value in ("true", "false", "null"):
                return ("literal", {"true": True, "false": False, "null": None}[value])
            if self.peek("("):
                return ("call", value, self.arguments())
            return ("name", value)
        raise ReadingProblem(f"the expression `{self.source}` is not read by the reading check")

    def evaluate(self, variables):
        return self.value(self.tree, variables)

    def value(self, node, variables):
        kind = node[0]
        if kind == "literal":
            return node[1]
        if kind == "list":
            return [self.value(item, variables) for item in node[1]]
        if kind == "name":
            if node[1] not in variables:
                raise CelError(node[1])
            return variables[node[1]]
        if kind == "field":
            target = self.value(node[1], variables)
            if not isinstance(target, dict) or node[2] not in target:
                raise CelError(node[2])
            return target[node[2]]
        if kind == "index":
            target, index = self.value(node[1], variables), self.value(node[2], variables)
            try:
                return target[index]
            except (KeyError, IndexError, TypeError) as error:
                raise CelError(str(index)) from error
        if kind == "?":
            return self.value(node[2] if self.value(node[1], variables) is True else node[3], variables)
        if kind == "!":
            return not self.value(node[1], variables)
        if kind == "neg":
            return -self.value(node[1], variables)
        if kind == "call":
            return self.call(node[1], node[2], variables)
        if kind == "&&":
            return self.value(node[1], variables) is True and self.value(node[2], variables) is True
        if kind == "||":
            return self.value(node[1], variables) is True or self.value(node[2], variables) is True
        left, right = self.value(node[1], variables), self.value(node[2], variables)
        try:
            return right.__contains__(left) if kind == "in" else CEL_OPERATORS[kind](left, right)
        except (TypeError, AttributeError) as error:
            raise CelError(kind) from error

    MACROS = ("filter", "map", "exists", "all")

    def call(self, name, arguments, variables):
        if name == "has":
            try:
                self.value(arguments[0], variables)
            except CelError:
                return False
            return True
        if name in self.MACROS and len(arguments) == 3 and arguments[1][0] == "name":
            return self.macro(name, arguments, variables)
        values = [self.value(argument, variables) for argument in arguments]
        try:
            if name == "type":
                return cel_type_of(values[0])
            if name == "distinct":
                return [v for i, v in enumerate(values[0]) if v not in values[0][:i]]
            if name == "flatten":
                return [v for part in values[0] for v in part]
            if name == "join":
                return (values[1] if len(values) > 1 else "").join(values[0])
            if name == "size":
                return len(values[0])
            if name == "string":
                return str(values[0])
            if name == "int":
                return int(values[0])
            if name == "double":
                return float(values[0])
            if name == "matches":
                return re.search(values[1].replace("(?<", "(?P<"), values[0]) is not None
            if name in ("startsWith", "endsWith"):
                return values[0].startswith(values[1]) if name == "startsWith" else values[0].endswith(values[1])
            if name == "contains":
                return values[1] in values[0]
            if name == "lowerAscii":
                return values[0].lower()
        except (TypeError, ValueError, IndexError, AttributeError) as error:
            raise CelError(name) from error
        raise ReadingProblem(f"the reading check does not evaluate CEL's `{name}`")

    def macro(self, name, arguments, variables):
        """CEL's comprehension macros over a list, or over a map's keys: `l.filter(x, p)`, `l.map(x, e)`,
        `l.exists(x, p)` and `l.all(x, p)`, for the yaml and json reading check (FBL 0.22)."""
        target = self.value(arguments[0], variables)
        if not isinstance(target, (list, dict)):
            raise CelError(name)
        bound = arguments[1][1]
        results = []
        for item in list(target):
            value = self.value(arguments[2], {**variables, bound: item})
            results.append((item, value))
        if name == "filter":
            return [item for item, value in results if value is True]
        if name == "map":
            return [value for _, value in results]
        if name == "exists":
            return any(value is True for _, value in results)
        return all(value is True for _, value in results)


CEL_TYPES = {"map": "\x00type:map", "list": "\x00type:list", "string": "\x00type:string", "int": "\x00type:int",
             "double": "\x00type:double", "bool": "\x00type:bool", "null_type": "\x00type:null"}


def cel_type_of(value):
    """What CEL's type() gives for a value read from a yaml or json body, compared with the names in CEL_TYPES."""
    if isinstance(value, bool):
        return CEL_TYPES["bool"]
    if isinstance(value, dict):
        return CEL_TYPES["map"]
    if isinstance(value, list):
        return CEL_TYPES["list"]
    if isinstance(value, str):
        return CEL_TYPES["string"]
    if isinstance(value, int):
        return CEL_TYPES["int"]
    if isinstance(value, float):
        return CEL_TYPES["double"]
    return CEL_TYPES["null_type"]


SELECTOR_SEGMENT = re.compile(r"^(?P<name>[^\[\]]+)(?:\[(?P<path>[^=\]]+)=(?P<quote>['\"])(?P<value>.*)(?P=quote)\])?$")


class GrammarTree:
    """The tree of a grammar body as FBL section 4.9 presents it: names, children, spans, texts, document order,
    selectors and the CEL value of a node (section 4.1.4)."""

    def __init__(self, root, text):
        self.root, self.text = root, text
        self.parent, self.order = {}, {}
        stack = [root]
        while stack:
            node = stack.pop()
            self.order[id(node)] = len(self.order)
            children = self.children(node)
            for child in children:
                self.parent[id(child)] = node
            stack.extend(reversed(children))

    def is_token(self, node):
        return isinstance(node, Token)

    def name(self, node):
        return node.type if self.is_token(node) else str(node.data)

    def children(self, node):
        return [] if self.is_token(node) else [child for child in node.children if child is not None]

    def span(self, node):
        if node is self.root:
            return 0, len(self.text)
        if self.is_token(node):
            return node.start_pos, node.end_pos
        return None if node.meta.empty else (node.meta.start_pos, node.meta.end_pos)

    def text_of(self, node):
        span = self.span(node)
        return "" if span is None else self.text[span[0]:span[1]]

    def ancestors(self, node):
        while id(node) in self.parent:
            node = self.parent[id(node)]
            yield node

    def ordered(self, nodes):
        unique = {id(node): node for node in nodes}
        return [node for _, node in sorted((self.order[key], node) for key, node in unique.items())]

    def select(self, context, selector):
        """The nodes a selector reaches (section 4.9's table), in document order."""
        if selector == ".":
            return [context]
        if selector.startswith("/"):
            context, selector = self.root, selector[1:]
        nodes = [context]
        for segment in [part for part in selector.split("/") if part]:
            if segment == "**":
                reached = []
                for node in nodes:
                    reached.extend(self.descendants(node))
                nodes = reached
                continue
            if segment in ("..", "+"):  # FBL 0.15, in a slot
                reached = []
                for node in nodes:
                    holder = self.parent.get(id(node))
                    if holder is None:
                        continue
                    if segment == "..":
                        reached.append(holder)
                        continue
                    siblings = [c for c in self.children(holder)]
                    place = next((i for i, c in enumerate(siblings) if c is node), None)
                    if place is not None and place + 1 < len(siblings):
                        reached.append(siblings[place + 1])
                nodes = reached
                continue
            match = SELECTOR_SEGMENT.match(segment)
            if not match:
                raise ReadingProblem(f"the selector `{selector}` has a segment the reading check does not read")
            reached = []
            for node in nodes:
                for child in self.children(node):
                    if match["name"] != "*" and self.name(child) != match["name"]:
                        continue
                    if match["path"] and not any(self.text_of(found) == match["value"]
                                                 for found in self.select(child, match["path"])):
                        continue
                    reached.append(child)
            nodes = reached
        return self.ordered(nodes)

    def descendants(self, node):
        found, stack = [], [node]
        while stack:
            current = stack.pop()
            found.append(current)
            stack.extend(self.children(current))
        return found

    def cel(self, node):
        """A node as CEL sees it: its type, text and children, an optional part that matched nothing being null."""
        if node is None:
            return None
        if self.is_token(node):
            return {"type": node.type, "text": str(node), "children": []}
        return {"type": str(node.data), "text": self.text_of(node), "children": [self.cel(c) for c in node.children]}


class ToolTypes:
    """The tool type specifications by origin (`language.origin`), for the reading check's typeMap and attribute
    types (DISL section 11.2)."""

    specifications = None

    @classmethod
    def of(cls, origin):
        if cls.specifications is None:
            cls.specifications = {}
            for path in sorted(repository.glob("definitions/**/*.dis")) + sorted(root.glob("**/*.dis")):
                if "refused" in path.parts or "legacy" in path.parts:
                    continue
                try:
                    document = json.loads(path.read_text(encoding="utf-8"))
                except ValueError:
                    continue
                cls.specifications.setdefault(document.get("language", {}).get("origin"), document)
        return cls.specifications.get(origin)


NUMBER_TEXT = re.compile(r"[-+]?(\d+\.?\d*|\.\d+)([eE][-+]?\d+)?")


class Values(list):
    """The values a slot reads, for a reading by the binding alone (FBL 0.12), where no specification says whether an
    attribute is `many`: a fixture that states a list is compared with all of them, one that states a value with the
    first."""


class ToolType:
    """A tool type's specification as a binding's rule types meet it: the type map's entry of a rule type and the
    metamodel's declaration of an attribute (DISL section 11.2)."""

    def __init__(self, specification):
        self.type_map = specification.get("persistence", {}).get("typeMap") or {}
        self.metamodel = specification.get("metamodel", {})

    def mapped(self, rule_type):
        """The type map's entry for the rule's type: ('diagram' | 'relation' | 'element' | other, its renames)."""
        entry = self.type_map.get(rule_type)
        if not entry:
            return ("relation" if rule_type in self.metamodel.get("relations", {}) else "element"), {}, rule_type
        target = entry.get("as", rule_type)
        renames = entry.get("attributes", {})
        if target == "diagram":
            return "diagram", renames, None
        if target in self.metamodel.get("relations", {}):
            return "relation", renames, target
        if target in ("header", "unreadable"):
            return target, renames, None
        return "element", renames, target

    def attribute_type(self, rule_type, attribute):
        """The metamodel's declaration of the attribute the binding's attribute maps to, or {} when it has none. An
        attribute of a constrained primitive, a data type with a `base` (DISL section 4.4), is declared with that base
        as its type, which is what its value is read as."""
        kind, renames, target = self.mapped(rule_type)
        name = renames.get(attribute, attribute)
        if kind == "diagram":
            return self.primitive(self.metamodel.get("diagram", {}).get("attributes", {}).get(name, {}))
        types = self.metamodel.get("relations" if kind == "relation" else "types", {})
        seen = set()
        while target and target not in seen:
            seen.add(target)
            declared = types.get(target, {})
            if name in declared.get("attributes", {}):
                return self.primitive(declared["attributes"][name])
            target = declared.get("extends")
            target = target[0] if isinstance(target, list) else target
        return {}

    def primitive(self, declared):
        """`declared` with the type of a constrained primitive replaced by its base, following a base that is itself one."""
        data_types = self.metamodel.get("dataTypes", {})
        kind, seen = declared.get("type"), set()
        while kind in data_types and "base" in data_types[kind] and kind not in seen:
            seen.add(kind)
            kind = data_types[kind]["base"]
        return declared if kind == declared.get("type") else {**declared, "type": kind}


class GrammarModel:
    """What reading a grammar body gives for one reading: the elements of the rules, in reading order, with their
    ids, parents and attributes; the attributes of the document from the rules the tool type maps as the diagram;
    and the findings. FBL sections 4.9, 5, 9.3 and, for `selectedView` and views, FBL 0.11."""

    def __init__(self, binding, folder, text, origin, view):
        reader = GrammarReader(binding["body"], folder)
        self.tree = GrammarTree(reader.read(text), text)
        self.findings = list(reader.findings)
        self.open_blocks = reader.open_blocks
        self.lines = reader.lines
        self.binding, self.origin = binding, origin
        specification = ToolTypes.of(origin)
        # A tool type read by a plugin, not through this binding, has no typeMap for it: the reading is the binding's
        # alone, each rule's type its own and each value as the binding reads it (FBL 0.12). So is the reading of an
        # origin no tool type has, a fixture's own binding (FBL 0.13), whose list attributes only the fixture states.
        self.alone = specification is None or specification.get("persistence", {}).get("format") != "fbl"
        self.tool = ToolType({} if self.alone else specification or {})
        self.metamodel = self.tool.metamodel
        self.views = self.read_views(view)
        self.selected = next((v for v in self.views if v["selected"]), None)
        self.elements, self.document, self.read_order = [], {}, []
        self.stored_ids = set()
        self.read_directives()
        self.read_ordinals()
        self.read_rules()

    def read_directives(self):
        """FBL 0.15, `body.prefixes`: the prefixes and bases the body declares, each in force from the end of its entry;
        a term under a prefix none is in force for makes the body unreadable."""
        settings = self.binding["body"].get("prefixes")
        self.prefixes, self.bases = settings, ([], [])
        if not settings:
            return
        directives = []
        for directive in settings["declarations"] + settings.get("bases", []):
            directives += [(self.tree.order[id(entry)], id(entry), entry, directive)
                           for entry in self.tree.select(self.tree.root, directive["at"])]
        declared, bases = [], []
        for _, _, entry, directive in sorted(directives, key=lambda d: d[:2]):
            end = self.tree.span(entry)[1]
            iri = self.whole(self.first_text(entry, directive["iri"]), bases[-1][1] if bases else None)
            if "name" in directive:
                declared.append((end, self.first_text(entry, directive["name"]), iri))
            else:
                bases.append((end, iri))
        self.bases = (declared, bases)
        inside = [self.tree.span(entry) for directive in settings["declarations"]
                  for entry in self.tree.select(self.tree.root, directive["at"])]
        for node in self.tree.descendants(self.tree.root):
            if not self.tree.is_token(node) or node.type not in settings["terminals"]:
                continue
            match = re.fullmatch(settings["prefixed"].replace("(?<", "(?P<"), str(node), re.DOTALL)
            start = node.start_pos
            if match and not any(a <= start < b for a, b in inside) and not any(
                    at <= start and name == match["prefix"] for at, name, _ in declared):
                raise ReadingProblem(f"the body is unreadable: the prefix '{match['prefix']}:' is not declared")

    def first_text(self, entry, slot):
        return next(iter(self.slot_values(entry, slot, None)), "")

    def whole(self, written, base):
        """A term written whole: what `absolute` keeps, its numeric escapes read, resolved against the base."""
        match = re.fullmatch(self.prefixes["absolute"].replace("(?<", "(?P<"), written, re.DOTALL)
        value = re.sub(r"\\u([0-9A-Fa-f]{4})|\\U([0-9A-Fa-f]{8})", lambda m: chr(int(m[1] or m[2], 16)),
                       match["value"] if match else written)
        if base is None:
            return value
        if not value:
            return base
        return value if re.match(r"[A-Za-z][A-Za-z0-9+.-]*:", value) else urljoin(base, value)

    def expanded(self, node, expand):
        """FBL 0.15, a slot's `expand`: a keyword's IRI, the IRI of a prefixed name under the last declaration in force
        where it stands, or the IRI written whole against the base in force there."""
        text = self.tree.text_of(node)
        if isinstance(expand, dict) and text in expand.get("keywords", {}):
            return expand["keywords"][text]
        start = self.tree.span(node)[0]
        declared, bases = self.bases
        match = re.fullmatch(self.prefixes["prefixed"].replace("(?<", "(?P<"), text, re.DOTALL)
        if match:
            found = [iri for at, name, iri in declared if at <= start and name == match["prefix"]]
            return found[-1] + re.sub(r"\\(.)", r"\1", match["local"]) if found else text
        in_force = [iri for at, iri in bases if at <= start]
        return self.whole(text, in_force[-1] if in_force else None)

    def read_ordinals(self):
        """FBL 0.15, `body.ordinals`: the nodes each numbering's selectors reach, numbered from 0 in document order, a node
        before the nodes it holds, and a token of the terminal `same` taking the number of an earlier one with its text."""
        self.ordinals = {}
        for name, numbering in self.binding["body"].get("ordinals", {}).items():
            nodes = []
            for selector in numbering["at"]:
                nodes.extend(self.tree.select(self.tree.root, selector))
            unique = {id(node): node for node in nodes if self.tree.span(node) is not None}.values()
            depth = lambda node: sum(1 for _ in self.tree.ancestors(node))
            seen, next_number = {}, 0
            for node in sorted(unique, key=lambda n: (self.tree.span(n)[0], -self.tree.span(n)[1], depth(n))):
                if self.tree.name(node) == numbering.get("same"):
                    text = self.tree.text_of(node)
                    if text not in seen:
                        seen[text] = next_number
                        next_number += 1
                    self.ordinals[(name, id(node))] = seen[text]
                else:
                    self.ordinals[(name, id(node))] = next_number
                    next_number += 1

    def read_views(self, wanted):
        """Every view of the binding's block rules for this reading's origin (section 9.3), the selected one marked."""
        views = []
        rules = [rule for rule in self.binding.get("blocks", []) if "at" in rule and "view" in rule]
        if any("origins" in rule for rule in rules):
            rules = [rule for rule in rules if self.origin in rule.get("origins", [])]
        for rule in rules:
            for entry in self.tree.select(self.tree.root, rule["at"]):
                values = self.slot_values(entry, rule["view"], None)
                views.append({"rule": rule, "entry": entry, "name": values[0] if values else None, "selected": False})
        views = [view for _, _, view in sorted((self.tree.order[id(v["entry"])], i, v) for i, v in enumerate(views))]
        if wanted is None:
            if views:
                views[0]["selected"] = True
        else:
            match = next((v for v in views if v["name"] is not None and v["name"].lower() == wanted.lower()), None)
            if match:
                match["selected"] = True
        return views

    def rules(self):
        return [("element", rule) for rule in self.binding.get("elements", [])] + [
            ("relation", rule) for rule in self.binding.get("relations", [])]

    def read_rules(self):
        selected = {}
        candidates = []
        for kind, rule in self.rules():
            for entry in self.tree.select(self.tree.root, rule["at"]):
                candidates.append((kind, rule, entry))
        matched = {id(entry) for _, _, entry in candidates}
        claimed = {}
        for kind, rule, entry in candidates:
            if id(entry) in claimed:
                continue
            if rule.get("selectedView") and not (self.selected and any(
                    a is self.selected["entry"] for a in self.tree.ancestors(entry))):
                continue
            if "when" in rule and not self.holds(rule["when"], entry, matched):
                continue
            claimed[id(entry)] = (kind, rule, entry)
        claims = sorted(((self.tree.order[key], claim) for key, claim in claimed.items()), key=lambda c: c[0])
        for _, (kind, rule, entry) in claims:
            element = {"kind": kind, "rule": rule, "entry": entry, "attributes": {}, "id": None, "parent": None}
            selected[id(entry)] = element
            self.read_order.append(element)
            parent_rules = rule.get("parent", {}).get("rules", [])
            element["parent"] = next((selected[id(a)] for a in self.tree.ancestors(entry)
                                      if id(a) in selected and selected[id(a)]["rule"]["name"] in parent_rules), None)
            enclosing = next((selected[id(a)] for a in self.tree.ancestors(entry) if id(a) in selected), None)
            identifier = rule.get("id", {}).get("from")
            if identifier:
                values = self.slot_values(entry, identifier, enclosing)
                element["id"] = values[0] if values else None
            for attribute, binding in rule.get("attributes", {}).items():
                value = self.attribute_value(rule, attribute, binding, entry, enclosing)
                if value is not None:
                    element["attributes"][attribute] = value
            self.place(element)
        # FBL 0.15, `body.order`: in the order the entries end, an entry held by another first.
        if self.binding["body"].get("order") == "closed":
            def closed(element):
                span = self.tree.span(element["entry"])
                return (span[1], -span[0], -sum(1 for _ in self.tree.ancestors(element["entry"])))
            self.read_order.sort(key=closed)
            self.elements.sort(key=closed)

    def sidecar_kinds(self):
        """The kinds of the binding's sidecar ids: a rule's `sidecar.kind`, or its type (FBL 0.12, section 8.6)."""
        return {self.sidecar_kind(rule) for _, rule in self.rules() if "sidecar" in rule.get("id", {})}

    def sidecar_kind(self, rule):
        return rule["id"]["sidecar"].get("kind", rule["type"])

    def identify(self, stored):
        """FBL 0.12, section 8.6: the ids of the elements whose rules keep them in the sidecar. Each element's natural
        key is its rule's `sidecar.key`, with `parent` the entry of the element it is contained in; holders of one
        kind and key are counted in reading order, and each later one is keyed with `ordinal` and its ordinal, or,
        without `ordinal`, has an id that is not stored. `stored` maps a kind and a key to the stored id; an element
        with none is marked `made`, an id DISL makes for it."""
        self.stored_ids = set(stored.values())
        counts = {}
        for element in self.read_order:
            sidecar = element["rule"].get("id", {}).get("sidecar")
            if not sidecar:
                continue
            parent = element["parent"]
            variables = {"entry": self.tree.cel(element["entry"]),
                         "parent": self.tree.cel(parent["entry"]) if parent else None,
                         "line": self.lines.line(self.tree.span(element["entry"])[0]), "registration": {}}
            try:
                key = Cel(sidecar["key"]).evaluate(variables)
            except CelError:
                key = None
            kind = self.sidecar_kind(element["rule"])
            counts[(kind, key)] = counts.get((kind, key), 0) + 1
            ordinal = counts[(kind, key)]
            if key is not None and ordinal > 1:
                key = key + sidecar["ordinal"].replace("{n}", str(ordinal)) if "ordinal" in sidecar else None
            element["key"] = key
            element["id"] = None if key is None else stored.get((kind, key), stored.get((None, key)) if "kind" not in sidecar else None)
            element["made"] = element["id"] is None

    def holds(self, expression, entry, matched):
        parent = next((a for a in self.tree.ancestors(entry) if id(a) in matched), None)
        variables = {"entry": self.tree.cel(entry), "parent": self.tree.cel(parent),
                     "line": self.lines.line(self.tree.span(entry)[0]) if self.tree.span(entry) else 0,
                     "registration": {}}
        try:
            return Cel(expression).evaluate(variables) is True
        except CelError:
            return False

    def mapped(self, rule):
        return self.tool.mapped(rule["type"])

    def attribute_type(self, rule, attribute):
        return self.tool.attribute_type(rule["type"], attribute)

    def attribute_value(self, rule, attribute, binding, entry, enclosing):
        declared = self.attribute_type(rule, attribute)
        if "holds" in binding:  # FBL 0.18: a flag, true when a node the slot reaches holds the text
            held = any(ascii_folded(value) == ascii_folded(binding["holds"])
                       for value in self.slot_values(entry, binding, enclosing) if isinstance(value, str))
            return Values([held]) if self.alone else held
        if "items" in binding:
            return [self.item(node, binding["items"], enclosing) for node in self.tree.select(entry, binding["node"])
                    if self.tree.span(node) is not None]
        read = self.slot_values(entry, binding, enclosing)
        for further in binding.get("or", []):  # FBL 0.15: the first present
            if read:
                break
            read = self.slot_values(entry, further, enclosing)
        values = [self.mapped_value(value, binding) for value in read]
        for further in binding.get("gather", []):
            values = values + self.slot_values(entry, further, enclosing)
        if declared.get("many"):
            return [self.converted(value, declared) for value in values]
        if self.alone:
            values = values or ([binding["default"]] if "default" in binding else [])
            return Values(self.converted(value, binding) for value in values)
        if not values:
            # A default is read as the attribute's type, as a written value is (FBL 0.5 section 5.2).
            return self.converted(binding["default"], declared) if "default" in binding else None
        return self.converted(values[0], declared)

    def item(self, node, slots, enclosing):
        """FBL 0.12, a slot's `items`: one structured value, each item attribute read from its slot relative to the
        item's node."""
        value = {}
        for name, slot in slots.items():
            found = self.slot_values(node, slot, enclosing)
            if found:
                value[name] = self.converted(found[0], slot) if self.alone else found[0]
        return value

    def mapped_value(self, value, binding):
        """A value through the attribute binding's `map`, wire value to model value (section 5.2)."""
        wire = binding.get("map")
        if not wire or not isinstance(value, str):
            return value
        return wire.get(value, value)

    def converted(self, value, declared):
        """A value read as text, as the type its declaration names; read by the binding alone, as its `number`
        option names it."""
        if self.alone and "number" in declared and isinstance(value, str) and NUMBER_TEXT.fullmatch(value):
            return float(value)
        return self.typed(value, declared)

    def typed(self, value, declared):
        kind = declared.get("type")
        if not isinstance(value, str):
            return value
        if kind == "int" and re.fullmatch(r"[-+]?\d+", value):
            return int(value)
        if kind == "number" and NUMBER_TEXT.fullmatch(value):
            return float(value)
        if kind == "bool" and value in ("true", "false"):
            return value == "true"
        return value

    def slot_values(self, entry, slot, enclosing):
        """Every value a slot reads from an entry, in document order (FBL 0.11: a `many` attribute's `{node}` slot
        reads every node it reaches; a single-valued one takes the first)."""
        if "node" in slot:
            values = []
            for node in self.tree.select(entry, slot["node"]):
                if self.tree.span(node) is None:
                    continue
                if "ordinal" in slot:
                    number = self.ordinals.get((slot["ordinal"], id(node)))
                    if number is not None:
                        values.append(str(number))
                    continue
                if slot.get("name"):
                    values.append(self.tree.name(node))
                    continue
                if slot.get("expand"):
                    values.append(self.expanded(node, slot["expand"]))
                    continue
                value = self.tree.text_of(node)
                if "match" in slot:
                    match = re.fullmatch(slot["match"].replace("(?<", "(?P<"), value, re.DOTALL)
                    if not match:
                        continue
                    value = match["value"]
                if "split" in slot:
                    values.extend(split_items(value, slot))
                    continue
                if "escape" in slot:
                    value = unescaped(value, slot["escape"]["with"], slot["escape"]["quote"], slot["escape"])
                values.append(value)
            return values
        if "value" in slot:
            try:
                value = Cel(slot["value"]).evaluate({"entry": self.tree.cel(entry), "line": self.lines.line(
                    self.tree.span(entry)[0]) if self.tree.span(entry) else 0, "registration": {}, "parent": None})
            except CelError:
                return []
            return [] if value is None else [value]
        if "parent" in slot:
            if enclosing is None or slot["parent"] not in enclosing["attributes"]:
                return []
            value = enclosing["attributes"][slot["parent"]]
            return value if isinstance(value, list) else [value]
        raise ReadingProblem(f"a slot of the grammar family the reading check does not read: {json.dumps(slot)}")

    def place(self, element):
        """An element as reading yields it: in `elements`, or, for a type the tool type maps as the diagram, in the
        document's attributes, a list attribute gathering the items of every entry in reading order and a single one
        taking the first; a relation, a header or an unreadable entry is in neither."""
        kind, renames, _ = self.mapped(element["rule"])
        element["mapped"] = kind
        if kind == "element" and element["kind"] == "element":
            self.elements.append(element)
        elif kind == "diagram":
            for attribute, value in element["attributes"].items():
                name = renames.get(attribute, attribute)
                if isinstance(value, list):
                    self.document[name] = self.document.get(name, []) + value
                else:
                    self.document.setdefault(name, value)


# FBL 0.13, section 4.9: the white space an item of a `split` slot is read without, Unicode's White_Space property,
# which is what the C4 tool's `StringSplitOptions.TrimEntries` (char.IsWhiteSpace) takes off too. Python's str.strip()
# also takes U+001C to U+001F, which are no White_Space, so the set is stated here.
WHITE_SPACE = "\t\n\v\f\r \x85\xa0\u1680\u2000\u2001\u2002\u2003\u2004\u2005\u2006\u2007\u2008\u2009\u200a\u2028\u2029\u202f\u205f\u3000"


def ascii_folded(text):
    """FBL 0.18, a slot's `holds`: a text with its ASCII letters in lower case and every other character as it is, so that
    `Market` holds `market` and no letter outside ASCII is folded."""
    return text.translate(ASCII_LOWER)


ASCII_LOWER = str.maketrans("ABCDEFGHIJKLMNOPQRSTUVWXYZ", "abcdefghijklmnopqrstuvwxyz")


def split_items(value, slot):
    """FBL 0.13, a slot's `split`: the value cut at every occurrence of the text, each piece without the white space at
    its start and end an item, an empty piece no item, and each item's escapes resolved after the cut."""
    items = []
    for piece in value.split(slot["split"]):
        item = piece.strip(WHITE_SPACE)
        if not item:
            continue
        if "escape" in slot:
            item = unescaped(item, slot["escape"]["with"], slot["escape"]["quote"])
        items.append(item)
    return items


def unescaped(value, escape, quote, settings=None):
    """FBL 0.11, a slot's `escape`: `with`+`quote` reads as `quote`, `with`+`with` as `with`, and `with` before any other
    character stays as it is. FBL 0.15: and `with` before a key of `sequences` as what it stands for, before a key of
    `unicode` and that many hexadecimal digits as that code point."""
    settings = settings or {}
    sequences, unicode = settings.get("sequences", {}), settings.get("unicode", {})
    result, index = [], 0
    while index < len(value):
        following = value[index + 1] if value[index] == escape and index + 1 < len(value) else None
        digits = unicode.get(following) if following else None
        hexadecimal = value[index + 2:index + 2 + digits] if digits else ""
        if following in sequences:
            result.append(sequences[following])
            index += 2
        elif digits and len(hexadecimal) == digits and re.fullmatch("[0-9A-Fa-f]+", hexadecimal) and int(hexadecimal, 16) <= 0x10FFFF:
            result.append(chr(int(hexadecimal, 16)))
            index += 2 + digits
        elif value[index] == escape and index + 1 < len(value) and value[index + 1] in (escape, quote):
            result.append(value[index + 1])
            index += 2
        else:
            result.append(value[index])
            index += 1
    return "".join(result)


def grammar_fixture_binding(path: Path, fixture):
    """The binding a fixture names and the folder of its FBL document, or None and None when it cannot be read."""
    reference = fixture["binding"].partition("#")[0]
    return fixture_binding(path.parent, fixture["binding"]), (path.parent / reference).resolve().parent


def reading_of_fixture(path: Path, fixture, binding, folder):
    """What the fixture's input reads as: a body, or a registration that names one (FBL section 8), and the origin of
    the reading, which is the registration's or, for a body opened alone, the first origin the binding claims."""
    input_path = path.parent / fixture["input"]
    view, registration = None, {}
    origin = (binding.get("claims", {}).get("origins") or [None])[0]
    registration_input = input_path.suffix == ".adp"
    if registration_input:
        registration, problem = parse_registration(input_path.read_bytes())
        if problem:
            raise ReadingProblem(f"the registration does not parse: {problem}")
        origin, view = registration["origin"], registration.get("view")
        if "body" in registration:
            input_path = input_path.parent / registration["body"]
        else:
            input_path = next((input_path.with_suffix(e) for e in binding.get("claims", {}).get("extensions", [])
                               if input_path.with_suffix(e).is_file()), input_path)
    text = input_path.read_bytes().decode("utf-8").removeprefix("﻿")
    model = GrammarModel(binding, folder, text, origin, view)
    legacy = binding.get("registration", {}).get("legacyLayout")
    if registration_input and legacy and "layout" not in registration:
        sidecar = input_path.parent / legacy.replace("{base}", input_path.stem)
        if sidecar.is_file():
            model.findings.extend(legacy_layout_findings(model, sidecar.read_text(encoding="utf-8")))
    stored = {}
    if registration.get("identities"):
        for key, value in registration["identities"].items():
            kind, separator, natural = key.partition(":")
            stored[(kind, natural) if separator and kind in model.sidecar_kinds() else (None, key)] = value
    else:
        legacy = binding.get("registration", {}).get("legacyIdentities")
        sidecar = input_path.parent / legacy.replace("{base}", input_path.stem) if legacy else None
        if sidecar is not None and sidecar.is_file():
            text = sidecar.read_text(encoding="utf-8")
            kinds, lines = model.sidecar_kinds(), Lines(text)
            for start, entry in legacy_identity_entries(text):
                if entry.get("kind") in kinds:
                    stored[(entry["kind"], entry.get("key"))] = entry.get("id")
                else:
                    model.findings.append({"rule": "fbl.stale-view-data", "line": lines.line(start)})
    model.identify(stored)
    return model


def legacy_identity_entries(text):
    """FBL 0.12, section 8.7: the entries of a legacy identities file, a JSON array of `{id, kind, key}`, each with the
    offset it starts at."""
    decoder = json.JSONDecoder()
    index = text.index("[") + 1
    entries = []
    while True:
        while index < len(text) and text[index] in " \t\r\n,":
            index += 1
        if index >= len(text) or text[index] == "]":
            return entries
        entry, end = decoder.raw_decode(text, index)
        entries.append((index, entry))
        index = end


def legacy_layout_findings(model, text):
    """FBL 0.11, section 8.7: what reading a legacy layout reports for the reading's view. The view's object and its
    element keys are matched ignoring the case of ASCII letters; of two keys that match one id the first applies and
    each later one is `fbl.duplicate-key`, and a key that names no element of the body is `fbl.stale-view-data`, each
    at its line in the sidecar. The other views of the file are not read."""
    findings = []
    view = model.selected["name"] if model.selected else None
    layout = json.loads(text, object_pairs_hook=list)
    entries = next((value for key, value in layout if view is not None and key.lower() == view.lower()), None)
    if entries is None:
        return findings
    ids = {element["id"].lower(): element["id"] for element in model.elements if element["id"]}
    applied = set()
    lines = Lines(text)
    searched = 0
    for key, _ in entries:
        searched = text.index(json.dumps(key), searched)
        line = lines.line(searched)
        if key.lower() not in ids:
            findings.append({"rule": "fbl.stale-view-data", "line": line})
        elif key.lower() in applied:
            findings.append({"rule": "fbl.duplicate-key", "line": line})
        applied.add(key.lower())
    return findings


def same_value(expected, actual) -> bool:
    """Whether a value read equals the fixture's, of the same JSON type (a bool is not a number). FBL 0.12: values read
    by the binding alone (Values) are compared as a list when the fixture states one and as the first otherwise, none
    being null, and a
    text read so equals a fixture's number or bool that it is written as."""
    if isinstance(actual, Values):
        if isinstance(expected, list):
            return len(expected) == len(actual) and all(same_value(e, written(e, a)) for e, a in zip(expected, actual))
        return expected is None if not actual else same_value(expected, written(expected, actual[0]))
    if isinstance(expected, dict) and isinstance(actual, dict):
        return expected.keys() == actual.keys() and all(same_value(expected[k], written(expected[k], actual[k])) for k in expected)
    if isinstance(expected, bool) or isinstance(actual, bool):
        return isinstance(expected, bool) and isinstance(actual, bool) and expected == actual
    if isinstance(expected, list) and isinstance(actual, list):
        return len(expected) == len(actual) and all(same_value(e, a) for e, a in zip(expected, actual))
    return type(expected) is type(actual) and expected == actual or (
        isinstance(expected, (int, float)) and isinstance(actual, (int, float)) and expected == actual)


def written(expected, actual):
    """A text read by the binding alone, as the fixture's number or bool when it is written as one."""
    if isinstance(actual, str) and not isinstance(expected, str):
        if isinstance(expected, bool) and actual in ("true", "false"):
            return actual == "true"
        if isinstance(expected, (int, float)) and NUMBER_TEXT.fullmatch(actual):
            return float(actual)
    return actual


YAML_DOCUMENT_START = re.compile(rb"---(?:[ \t].*)?\r?\n?\Z")


def yaml_stream_spans(body: bytes) -> list[tuple[int, int]]:
    """FBL 0.22, section 4.3: the own span of each document of a YAML stream read with `stream: "documents"`. A
    document starts at its `---` line, or at the body's first byte for a first document without one, and at a run of
    directive lines right above its `---` line; it ends before the next document starts, or at the end of the body.
    Lines with no content before the first `---` line belong to the first document."""
    lines = body.splitlines(keepends=True)
    offsets, position = [], 0
    for line in lines:
        offsets.append(position)
        position += len(line)
    starts = []
    for index, line in enumerate(lines):
        if not YAML_DOCUMENT_START.match(line):
            continue
        first = index
        while first > 0 and lines[first - 1].startswith(b"%"):
            first -= 1
        starts.append(offsets[first])
    if not starts:
        return [(0, len(body))] if body.strip() else []
    leading = body[:starts[0]]
    if any(line.strip() and not line.lstrip().startswith(b"#") for line in leading.splitlines()):
        starts.insert(0, 0)  # a first document without a --- line
    else:
        starts[0] = 0  # only comments and blank lines stand before the first --- line
    return [(start, end) for start, end in zip(starts, [*starts[1:], len(body)])]


def check_yaml_stream(path: Path, fixture) -> str | None:
    """FBL 0.22, sections 4.3 and 6.2: in a fixture whose binding reads every document of a YAML stream, the input and
    every step's bytes are a YAML stream of as many documents as section 4.3 gives spans; a removal of an element read
    at the root removes one document's span exactly, and an add at the root is written at the end of the body as a
    document of its own, after a `---` line."""
    binding = fixture_binding(path.parent, fixture["binding"])
    body = binding.get("body", {}) if binding else {}
    if body.get("family") != "yaml" or body.get("stream") != "documents":
        return None
    import yaml
    root_types = {rule["type"] for rule in binding.get("elements", []) if rule.get("at") == "/*"}
    document = (path.parent / fixture["input"]).read_bytes()
    for index, step in enumerate([None, *fixture["steps"]]):
        where = "the input" if step is None else f"step {index}"
        if step is not None:
            edit = step.get("edit", {})
            splices = [splice for splice in step["splices"] if "file" not in splice]
            spans = yaml_stream_spans(document)
            if "remove" in edit and len(splices) == 1 and splices[0]["operation"] == "remove-entry":
                span = (splices[0]["start"], splices[0]["end"])
                if span not in spans:
                    return f"{where}: the removal removes {span[0]}..{span[1]}, which is not the span of a document of the stream ({spans}; FBL 0.22, section 6.2)"
            if edit.get("add", {}).get("type") in root_types:
                for splice in splices:
                    if splice["operation"] != "insert-entry":
                        continue
                    lead = "" if not document or document.endswith(b"\n") else "\n"
                    if splice["start"] != len(document):
                        return f"{where}: a document added at the root is written at {splice['start']}, not at the end of the body ({len(document)}; FBL 0.22, section 6.2)"
                    if document and not splice["text"].startswith(lead + "---"):
                        return f"{where}: a document added at the root does not start with its --- line (FBL 0.22, section 6.2)"
            document, _, _ = apply_splices(document, step["splices"])
            if "expect" in step:
                document = step["expect"].encode("utf-8")
        try:
            documents = list(yaml.safe_load_all(document.decode("utf-8")))
        except yaml.YAMLError as error:
            return f"{where} is not a YAML stream: {str(error).splitlines()[0]}"
        if len(documents) != len(yaml_stream_spans(document)):
            return f"{where} holds {len(documents)} YAML document(s), and section 4.3 gives {len(yaml_stream_spans(document))} span(s)"
    return None


class YamlEntry:
    """A node of a yaml body's lossless reading, as the reading check walks it: its typed value (CEL's view, section
    4.1.4), its written text when it is a scalar (section 4.1.5), its parent, its key or index, the line it starts on
    and its place in document order."""

    def __init__(self, typed, text, node, parent, key, line, order):
        self.typed, self.text, self.node, self.parent, self.key, self.line, self.order = typed, text, node, parent, key, line, order
        self.members = {}


class YamlTree:
    """The lossless reading of a yaml body for the reading check (FBL 0.5 sections 4.1, 4.2, 4.3; FBL 0.22 for
    `stream: "documents"`): a tree of entries over the composed YAML nodes, typed by the core schema with timestamps
    read as text, as a binding reads them."""

    def __init__(self, text, stream):
        import yaml

        class Loader(yaml.SafeLoader):
            pass

        Loader.yaml_implicit_resolvers = {
            first: [(tag, pattern) for tag, pattern in resolvers if tag != "tag:yaml.org,2002:timestamp"]
            for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()}
        self.loader = Loader("")
        self.order = 0
        try:
            documents = list(yaml.compose_all(text, Loader=Loader))  # noqa: S506 - a SafeLoader subclass
        except yaml.YAMLError as error:
            raise ReadingProblem(f"the body is unreadable: {str(error).splitlines()[0]}") from error
        if stream:
            spans = yaml_stream_spans(text.encode("utf-8"))
            lines = Lines(text)
            self.root = YamlEntry(None, None, None, None, None, 1, self.next())
            starts = [lines.line(len(text.encode("utf-8")[:start].decode("utf-8"))) for start, _ in spans]
            items = []
            for index, document in enumerate(documents):
                line = starts[index] if index < len(starts) else 1
                items.append(self.entry(document, self.root, index, line))
            self.root.members = dict(enumerate(items))
            self.root.typed = [item.typed for item in items]
        else:
            self.root = self.entry(documents[0] if documents else None, None, None, 1)

    def next(self):
        self.order += 1
        return self.order

    def entry(self, node, parent, key, line=None):
        import yaml
        line = line if line is not None else (node.start_mark.line + 1 if node is not None else parent.line)
        made = YamlEntry(None, None, node, parent, key, line, self.next())
        if isinstance(node, yaml.MappingNode):
            for key_node, value_node in node.value:
                made.members[self.loader.construct_object(key_node, deep=True)] = self.entry(value_node, made, key_node.value)
            made.typed = {k: m.typed for k, m in made.members.items()}
        elif isinstance(node, yaml.SequenceNode):
            made.members = {i: self.entry(n, made, i) for i, n in enumerate(node.value)}
            made.typed = [m.typed for m in made.members.values()]
        elif node is not None:
            made.typed = self.loader.construct_object(node, deep=True)
            made.text = node.value
        return made

    def ancestors(self, entry):
        entry = entry.parent
        while entry is not None:
            yield entry
            entry = entry.parent

    def descendants(self, entry):
        for member in entry.members.values():
            yield member
            yield from self.descendants(member)

    def select(self, context, selector):
        """The entries a selector reaches from the root (absolute) or from the context (relative), in document order,
        with the values of its {capture} segments (section 4.2)."""
        start = self.root if selector.startswith("/") else context
        segments = [s for s in selector.strip("/").split("/") if s] if selector.strip("/") else []
        reached = [(start, {})]
        for segment in segments:
            following = []
            for entry, path in reached:
                if segment == "**":
                    following.append((entry, path))
                    following.extend((d, path) for d in self.descendants(entry))
                elif segment == "*":
                    following.extend((m, path) for m in entry.members.values())
                elif segment.startswith("{") and segment.endswith("}"):
                    if isinstance(entry.typed, dict):
                        following.extend((m, {**path, segment[1:-1]: k}) for k, m in entry.members.items())
                else:
                    key = int(segment) if segment.isdigit() and isinstance(entry.typed, list) else segment
                    if key in entry.members:
                        following.append((entry.members[key], path))
            seen, reached = set(), []
            for entry, path in following:
                if id(entry) not in seen:
                    seen.add(id(entry))
                    reached.append((entry, path))
        return sorted(reached, key=lambda r: r[0].order)


class YamlModel:
    """What reading a yaml body through a binding gives, for the reading check: the elements and relations of the
    rules in document order, each claimed by the first rule in the binding's order whose `when` holds (section 5.1),
    with its parent (section 5.5), its id when the binding stores one (section 5.3) and its attributes (section 5.2);
    the attributes of the rules the tool type maps as the diagram are the document's (DISL section 11.2)."""

    def __init__(self, binding, text, origin):
        self.binding = binding
        self.tree = YamlTree(text, binding["body"].get("stream") == "documents")
        specification = ToolTypes.of(origin) if origin else None
        self.tool = ToolType(specification or {})
        self.alone = specification is None
        self.elements, self.document, self.findings, self.stored_ids = [], {}, [], set()
        self.read()

    def variables(self, entry, matched, path):
        parent = next((a for a in self.tree.ancestors(entry) if id(a) in matched), None)
        return {"entry": entry.typed, "parent": parent.typed if parent is not None else None, "path": path,
                "line": entry.line, "registration": {}, **CEL_TYPES}

    def read(self):
        rules = [("element", r) for r in self.binding.get("elements", [])] + [("relation", r) for r in self.binding.get("relations", [])]
        candidates = [(kind, rule, entry, path) for kind, rule in rules for entry, path in self.tree.select(self.tree.root, rule["at"])]
        matched = {id(entry) for _, _, entry, _ in candidates}
        claimed = {}
        for kind, rule, entry, path in candidates:
            if id(entry) in claimed:
                continue
            if "when" in rule:
                try:
                    if Cel(rule["when"]).evaluate(self.variables(entry, matched, path)) is not True:
                        continue
                except CelError:
                    continue
            claimed[id(entry)] = (kind, rule, entry, path)
        selected = {}
        for kind, rule, entry, path in sorted(claimed.values(), key=lambda c: c[2].order):
            element = {"kind": kind, "rule": rule, "entry": entry, "attributes": {}, "id": None, "parent": None}
            selected[id(entry)] = element
            parent_rules = rule.get("parent", {}).get("rules", [])
            element["parent"] = next((selected[id(a)] for a in self.tree.ancestors(entry)
                                      if id(a) in selected and selected[id(a)]["rule"]["name"] in parent_rules), None)
            variables = self.variables(entry, matched, path)
            identifier = rule.get("id", {}).get("from")
            if identifier:
                found = self.slot(entry, identifier, variables, {"type": "string"})
                element["id"] = None if found is None else str(found)
            for attribute, attribute_binding in rule.get("attributes", {}).items():
                declared = self.tool.attribute_type(rule["type"], attribute)
                value = self.slot(entry, attribute_binding, variables, declared)
                if value is None and "default" in attribute_binding:
                    value = attribute_binding["default"]
                if value is not None:
                    wire = attribute_binding.get("map")
                    element["attributes"][attribute] = wire.get(value, value) if wire and isinstance(value, str) else value
            mapped_kind = self.tool.mapped(rule["type"])[0]
            if mapped_kind == "diagram":
                for attribute, value in element["attributes"].items():
                    self.document.setdefault(attribute, value)
            elif mapped_kind not in ("header", "unreadable"):
                self.elements.append(element)

    def slot(self, entry, slot, variables, declared):
        """The value a slot reads from an entry, or None when it is absent: a key's written text for a string
        attribute and with read text, its typed value otherwise (section 5.2, Reading a scalar)."""
        if "value" in slot:
            try:
                return Cel(slot["value"]).evaluate(variables)
            except CelError:
                return None
        if "capture" in slot:
            return variables["path"].get(slot["capture"])
        if "key" not in slot:
            return None
        holder = entry
        if "child" in slot:
            reached = self.tree.select(entry, slot["child"].lstrip("/") if not slot["child"].startswith("/") else slot["child"])
            if not reached:
                return None
            holder = reached[0][0]
        member = holder.members.get(slot["key"]) if isinstance(holder.typed, dict) else None
        if member is None:
            return None
        if member.text is None:
            return member.typed
        as_text = slot.get("read") == "text" or (slot.get("read") != "typed" and not self.alone and declared.get("type") in (None, "string", "text"))
        if member.typed is None and member.text == "":
            return None if declared.get("type") not in (None, "string", "text") else ""
        if as_text:
            return member.text
        value = member.typed
        if declared.get("type") == "number" and isinstance(value, int) and not isinstance(value, bool):
            return float(value)
        return value


def folder_glob(glob: str) -> re.Pattern:
    """A folder subject's glob as a pattern over `/`-separated relative paths (FBL section 10.1): `*` within one
    segment, `**` any number of segments, `?` one character."""
    pattern, index = "", 0
    while index < len(glob):
        if glob.startswith("**/", index):
            pattern, index = pattern + "(?:[^/]+/)*", index + 3
        elif glob.startswith("**", index):
            pattern, index = pattern + ".*", index + 2
        elif glob[index] == "*":
            pattern, index = pattern + "[^/]*", index + 1
        elif glob[index] == "?":
            pattern, index = pattern + "[^/]", index + 1
        else:
            pattern, index = pattern + re.escape(glob[index]), index + 1
    return re.compile(pattern + r"\Z")


class YamlFolderModel:
    """What reading a folder subject of yaml files gives, for the reading check (FBL section 10.3): the folder the
    registration is in, or the one its `body` names, read file by file in the ordinal order of the relative paths,
    each file through the rules whose `files` name its file rule, as if it were a body of its own."""

    def __init__(self, binding, registration_path: Path):
        registration, problem = parse_registration(registration_path.read_bytes())
        if problem:
            raise ReadingProblem(f"the registration does not parse: {problem}")
        folder = registration_path.parent / registration["body"] if "body" in registration else registration_path.parent
        body = binding["body"]
        ignore = [folder_glob(g) for g in body.get("ignore", [])]
        relative = sorted(p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file())
        recognise = body.get("recognise", {})
        if not all(any(folder_glob(g).match(r) for r in relative) for g in recognise.get("all", [])) or \
                ("any" in recognise and not any(folder_glob(g).match(r) for g in recognise["any"] for r in relative)) or \
                any(folder_glob(g).match(r) for g in recognise.get("none", []) for r in relative):
            raise ReadingProblem("the body is unreadable: the folder is not recognised")
        self.elements, self.document, self.findings, self.stored_ids = [], {}, [], set()
        for name in relative:
            if any(i.match(name) for i in ignore):
                continue
            rule = next((f for f in body.get("files", []) if folder_glob(f["glob"]).match(name)), None)
            if rule is None:
                continue
            part = {**binding, "body": {"kind": "file", "family": rule["family"]},
                    "elements": [r for r in binding.get("elements", []) if rule["name"] in r.get("files", [])],
                    "relations": [r for r in binding.get("relations", []) if rule["name"] in r.get("files", [])]}
            model = YamlModel(part, (folder / name).read_bytes().decode("utf-8").removeprefix("\ufeff"),
                              registration["origin"])
            self.elements.extend(model.elements)
            for attribute, value in model.document.items():
                self.document.setdefault(attribute, value)


def check_yaml_reading(path: Path, fixture, binding) -> str | None:
    """The reading check for a fixture whose binding reads every document of a YAML stream (FBL 0.22, section 4.3),
    which is where yaml bindings are read by this check: what reading its input gives
    against the fixture's `read`, element by element in document order, with their types, parents, stored ids and the
    attributes the fixture names, and the document's attributes."""
    expected = fixture.get("read")
    input_path = path.parent / fixture["input"]
    origin = (binding.get("claims", {}).get("origins") or [None])[0]
    try:
        if binding.get("body", {}).get("kind") == "folder" and input_path.suffix == ".adp":
            model = YamlFolderModel(binding, input_path)
        elif input_path.suffix == ".adp" or binding.get("body", {}).get("kind") != "file":
            return None
        else:
            model = YamlModel(binding, input_path.read_bytes().decode("utf-8").removeprefix("﻿"), origin)
    except ReadingProblem as problem:
        return None if expected.get("unreadable") else f"reading: {problem}"
    if expected.get("unreadable"):
        return "reading: the fixture says the body is unreadable, and it reads"
    if "elements" in expected:
        read = model.elements
        if len(read) != len(expected["elements"]):
            listed = ", ".join(f"{e['rule']['type']} {e['id'] or e['rule']['name']}" for e in read)
            return f"reading: {len(read)} element(s) read ({listed}), and the fixture lists {len(expected['elements'])}"
        position = {id(element): index for index, element in enumerate(read)}
        for index, (want, got) in enumerate(zip(expected["elements"], read), start=1):
            where = f"reading: element {index} ({want['id']})"
            if want["type"] != got["rule"]["type"]:
                return f"{where} is read as a {got['rule']['type']}, and the fixture says {want['type']}"
            if got["id"] is not None and want["id"] != got["id"]:
                return f"{where} is read with the id {got['id']}"
            if "parent" in want:
                parent = got["parent"]
                parent_id = None if parent is None else expected["elements"][position[id(parent)]]["id"]
                if want["parent"] != parent_id:
                    return f"{where} is read inside {parent_id}, and the fixture says {want['parent']}"
            for attribute, value in want.get("attributes", {}).items():
                actual = got["attributes"].get(attribute)
                if not same_value(value, actual) and not (value is None and attribute not in got["attributes"]):
                    return f"{where}: {attribute} reads {json.dumps(actual)}, and the fixture says {json.dumps(value)}"
    if "document" in expected:
        for attribute, value in expected["document"].get("attributes", {}).items():
            actual = model.document.get(attribute)
            if not same_value(value, actual) and not (value is None and attribute not in model.document):
                return f"reading: the document's {attribute} reads {json.dumps(actual)}, and the fixture says {json.dumps(value)}"
    return None


def check_reading(path: Path, fixture) -> str | None:
    """The reading check (FBL 0.11, research R20): for a fixture whose binding is of the grammar family, (FBL 0.22) whose
    yaml binding reads a stream's documents or a folder of yaml files, or (spec 086) whose binding is of the bullets
    family and whose input is a body rather than a registration, what reading its input gives against the fixture's
    `read`. Returns the first difference, if any."""
    expected = fixture.get("read")
    binding, folder = grammar_fixture_binding(path, fixture)
    if expected is not None and binding is not None and (binding.get("body", {}).get("stream") == "documents" or (
            binding.get("body", {}).get("kind") == "folder"
            and {f.get("family") for f in binding["body"].get("files", [])} == {"yaml"})):
        return check_yaml_reading(path, fixture, binding)
    family = (binding or {}).get("body", {}).get("family")
    if expected is None or binding is None or family not in ("grammar", "bullets"):
        return None
    try:
        if family == "bullets" and fixture["input"].endswith(".adp"):
            return None  # the elements a registration's blocks hold (DESL section 5.5) are not read by this check
        if family == "bullets":  # the bullets family (FBL section 4.8), read with its tool type's specification
            model = bullets_reading_of_fixture(path, fixture, binding)
        else:
            model = reading_of_fixture(path, fixture, binding, folder)
    except ReadingProblem as problem:
        if expected.get("unreadable") and "unreadable" in str(problem):
            return None
        return f"reading: {problem}"
    if expected.get("unreadable"):
        return "reading: the fixture says the body is unreadable, and it reads"
    if "elements" in expected:
        read = model.elements
        if len(read) != len(expected["elements"]):
            listed = ", ".join(f"{e['rule']['type']} {e['id']}" for e in read)
            return f"reading: {len(read)} element(s) read ({listed}), and the fixture lists {len(expected['elements'])}"
        position = {id(element): index for index, element in enumerate(read)}
        for index, (want, got) in enumerate(zip(expected["elements"], read), start=1):
            where = f"reading: element {index} ({want['id']})"
            if want["type"] != got["rule"]["type"]:
                return f"{where} is read as a {got['rule']['type']}, and the fixture says {want['type']}"
            if got["id"] is not None and want["id"] != got["id"]:
                return f"{where} is read with the id {got['id']}"
            if got.get("made") and want["id"] in model.stored_ids:
                return f"{where} is read without a stored id, and the fixture gives it the stored id {want['id']}"
            if "parent" in want:
                parent = got["parent"]
                parent_id = None if parent is None else expected["elements"][position[id(parent)]]["id"] \
                    if id(parent) in position else parent["id"]
                if want["parent"] != parent_id:
                    return f"{where} is read inside {parent_id}, and the fixture says {want['parent']}"
            for attribute, value in want.get("attributes", {}).items():
                actual = got["attributes"].get(attribute)
                if not same_value(value, actual) and not (value is None and attribute not in got["attributes"]):
                    return f"{where}: {attribute} reads {json.dumps(actual)}, and the fixture says {json.dumps(value)}"
    if "document" in expected:
        for attribute, value in expected["document"].get("attributes", {}).items():
            actual = model.document.get(attribute)
            if not same_value(value, actual) and not (value is None and attribute not in model.document):
                return f"reading: the document's {attribute} reads {json.dumps(actual)}, and the fixture says {json.dumps(value)}"
    if "findings" in expected:
        got = sorted((f["rule"], f["line"]) for f in model.findings)
        want = [f for f in expected["findings"] if f["rule"] in GRAMMAR_FINDINGS]
        remaining = list(got)
        for finding in want:
            match = next((g for g in remaining if g[0] == finding["rule"] and finding.get("line", g[1]) == g[1]), None)
            if match is None:
                return f"reading: no {finding['rule']} is read{' at line ' + str(finding['line']) if 'line' in finding else ''}; read: {got}"
            remaining.remove(match)
        if remaining:
            return f"reading: {remaining[0][0]} is read at line {remaining[0][1]}, which the fixture does not list"
    return None


def resolve_names(document) -> list[str]:
    """Checks the names an FBL document's rules refer to (FBL section 14.1, step 4) and returns a problem per
    unresolved name, each with the JSON Pointer of where it is used."""
    problems = []
    for binding_name, binding in document.get("bindings", {}).items():
        base = f"/bindings/{binding_name}"
        rules = {}
        for kind in ("elements", "relations", "blocks"):
            for index, rule in enumerate(binding.get(kind, [])):
                rules[rule["name"]] = (rule, f"{base}/{kind}/{index}")
        file_rules = {rule["name"] for rule in binding.get("body", {}).get("files", [])}
        sections = {section["name"] for section in binding.get("sections", [])}
        bullets = binding.get("body", {}).get("family") == "bullets"

        def known(names, pointer, allowed=()):
            for name in names:
                if name not in rules and name not in allowed:
                    problems.append(f"at {pointer}: names the rule {name!r}, which this binding does not have")

        for name, (rule, pointer) in rules.items():
            known(rule.get("parent", {}).get("rules", []), pointer + "/parent/rules")
            known(rule.get("remove", {}).get("cascade", []), pointer + "/remove/cascade")
            if bullets:  # a bullets rule's within names sections (FBL section 4.8)
                for section in rule.get("within", []):
                    if section not in sections:
                        problems.append(f"at {pointer}/within: names the section {section!r}, which this binding does not have")
            else:
                known(rule.get("within", []), pointer + "/within", allowed=("^",))
            for file_rule in rule.get("files", []):
                if file_rule not in file_rules:
                    problems.append(f"at {pointer}/files: names the file rule {file_rule!r}, which this binding does not have")
            for attribute, attribute_binding in rule.get("attributes", {}).items():
                reference = attribute_binding.get("reference") if isinstance(attribute_binding, dict) else None
                if not reference:
                    continue
                at = f"{pointer}/attributes/{attribute}/reference"
                known(reference.get("to", []), at + "/to")
                by = reference.get("by")
                for target in reference.get("to", []):
                    if target not in rules or by is None:
                        continue
                    target_rule = rules[target][0]
                    if by == "id":
                        if "from" not in target_rule.get("id", {}):
                            problems.append(f"at {at}/by: refers by id to the rule {target!r}, which stores no id ('id.from')")
                    elif by not in target_rule.get("attributes", {}):
                        problems.append(f"at {at}/by: the rule {target!r} binds no attribute {by!r}")
    return problems


def check_constants(document) -> list[str]:
    """Checks an insert's constants (FBL 0.8, section 14.1, step 6) and returns a problem per constant that stands in
    a binding of another family than yaml or json, or whose key the same rule also writes: through a writable
    attribute binding, its id or one of its ends. The schema refuses a constant beside emit, and on a binding whose
    file body names another family; a folder body's families are its file rules', checked here."""
    problems = []
    for binding_name, binding in document.get("bindings", {}).items():
        base = f"/bindings/{binding_name}"
        body = binding.get("body", {})
        file_families = {rule["name"]: rule.get("family") for rule in body.get("files", [])}
        for kind in ("elements", "relations"):
            for index, rule in enumerate(binding.get(kind, [])):
                constant = rule.get("insert", {}).get("constant")
                if not constant:
                    continue
                pointer = f"{base}/{kind}/{index}/insert/constant"
                families = [file_families.get(name) for name in rule.get("files", [])] or [body.get("family")]
                for family in families:
                    if family not in ("yaml", "json"):
                        problems.append(f"at {pointer}: a constant is written only in the yaml and json families, and this rule reads {family!r}")
                written = {}  # key -> what the rule writes there
                if not binding.get("readOnly") and not rule.get("readOnly"):
                    for attribute, attribute_binding in rule.get("attributes", {}).items():
                        if isinstance(attribute_binding, dict) and "key" in attribute_binding and "child" not in attribute_binding and not attribute_binding.get("readOnly"):
                            written.setdefault(attribute_binding["key"], f"the attribute {attribute!r}")
                    for slot_name, slot in (("id", rule.get("id", {}).get("from")), ("source", rule.get("source")), ("target", rule.get("target"))):
                        if isinstance(slot, dict) and "key" in slot and "child" not in slot:
                            written.setdefault(slot["key"], f"its {slot_name}")
                for key in constant:
                    if key in written:
                        problems.append(f"at {pointer}/{key}: the rule {rule['name']!r} also writes the key {key!r}, through {written[key]}")
    return problems


def check_origins(document) -> list[str]:
    """Checks the origins an FBL document's rules and resource captures name (FBL 0.10, section 14.1, step 6): every
    origin a rule's `origins` lists, and every origin `registration.resource.byOrigin` names, is one of the binding's
    `claims.origins`. Returns a problem per origin that is not, with the JSON Pointer of where it is named."""
    problems = []
    for binding_name, binding in document.get("bindings", {}).items():
        base = f"/bindings/{binding_name}"
        claimed = set(binding.get("claims", {}).get("origins", []))
        for kind in ("elements", "relations", "blocks"):
            for index, rule in enumerate(binding.get(kind, [])):
                for origin in rule.get("origins", []):
                    if origin not in claimed:
                        problems.append(f"at {base}/{kind}/{index}/origins: the rule {rule['name']!r} is read for {origin!r}, which the binding does not claim")
        for origin in binding.get("registration", {}).get("resource", {}).get("byOrigin", {}):
            if origin not in claimed:
                problems.append(f"at {base}/registration/resource/byOrigin: names the origin {origin!r}, which the binding does not claim")
    return problems


def check_members(document) -> list[str]:
    """Checks FBL 0.14's inserts of a member (section 14.1, step 6) and returns a problem per finding: a rule of the yaml
    or json family whose `at` ends in a `{c}` segment and that has an `insert` binds an attribute to `{capture: c}`, the
    new member's key; and `refusals.key` and `refusals.duplicate` stand only on such an insert."""
    problems = []
    for binding_name, binding in document.get("bindings", {}).items():
        if binding.get("body", {}).get("family") not in ("yaml", "json"):
            continue
        for kind in ("elements", "relations"):
            for index, rule in enumerate(binding.get(kind, [])):
                insert = rule.get("insert")
                if not isinstance(insert, dict):
                    continue
                pointer = f"/bindings/{binding_name}/{kind}/{index}/insert"
                last = MEMBER_SEGMENT.search(rule.get("at", ""))
                if last:
                    captured = [b for b in rule.get("attributes", {}).values() if isinstance(b, dict) and b.get("capture") == last["capture"]]
                    if not captured:
                        problems.append(f"at {pointer}: the rule {rule['name']!r} adds a member named by {{{last['capture']}}}, and binds no attribute to that capture")
                else:
                    for refusal in ("key", "duplicate"):
                        if refusal in insert.get("refusals", {}):
                            problems.append(f"at {pointer}/refusals/{refusal}: the rule {rule['name']!r} adds no member, since its at does not end in a capture")
    return problems


# FBL 0.14, section 6.2: the last segment of an `at` that names the members of a mapping by their key.
MEMBER_SEGMENT = re.compile(r"/\{(?P<capture>[^}/]+)\}$")


def check_grammar_family(path: Path, document) -> list[str]:
    """Checks FBL 0.11's constructs that the schema cannot (section 14.1, step 6) and returns a problem per finding:
    `create.after` names attributes of the same rule; `gather` stands only on a read-only attribute binding;
    `selectedView` only in a binding with a block rule that has `view` (a block rule's `origins` are check_origins');
    and `recover.nested` and `recover.unclosed` name terminals of the binding's grammar,
    the terminals of `unclosed` ignored ones, as `atd-grammar.py --bindings` checks too. FBL 0.12: `items` stands only
    on an attribute that is `many` in the tool type's specification (items_not_many); the schema keeps `items` and
    `separator` to a `{node}` slot of the grammar family and `{n}` once in `sidecar.ordinal`. FBL 0.13: `split` stands
    only on a `many` attribute too (items_not_many), and holds neither character of its slot's `escape`
    (split_escape_collision); the schema keeps it to a `{node}` slot of the grammar family and from beside `items`."""
    problems = []
    for binding_name, binding in document.get("bindings", {}).items():
        base = f"/bindings/{binding_name}"
        views = any("view" in block for block in binding.get("blocks", []))
        for kind in ("elements", "relations"):
            for index, rule in enumerate(binding.get(kind, [])):
                pointer = f"{base}/{kind}/{index}"
                if rule.get("selectedView") and not views:
                    problems.append(f"at {pointer}/selectedView: the binding has no block rule with view, so no view is selected")
                attributes = rule.get("attributes", {})
                # FBL 0.16, section 14.1: an insert's continues and a remove's parts and whole stand only in the grammar family,
                # continues.same names attributes the rule binds, and whole stands only beside parts.
                family = binding.get("body", {}).get("family")
                continues = rule.get("insert", {}).get("continues") if isinstance(rule.get("insert"), dict) else None
                if continues is not None:
                    if family != "grammar":
                        problems.append(f"at {pointer}/insert/continues: continues stands only in a binding of the grammar family (FBL 0.16 section 14.1)")
                    for name in continues.get("same", {}):
                        if name not in attributes:
                            problems.append(f"at {pointer}/insert/continues/same/{name}: {name!r} is not an attribute the rule binds (FBL 0.16 section 14.1)")
                removal = rule.get("remove") if isinstance(rule.get("remove"), dict) else {}
                if family != "grammar" and ("parts" in removal or "whole" in removal):
                    problems.append(f"at {pointer}/remove: parts and whole stand only in a binding of the grammar family (FBL 0.16 section 14.1)")
                if "whole" in removal and "parts" not in removal:
                    problems.append(f"at {pointer}/remove/whole: whole stands only beside parts (FBL 0.16 section 14.1)")
                for attribute, attribute_binding in attributes.items():
                    if not isinstance(attribute_binding, dict):
                        continue
                    for name in attribute_binding.get("create", {}).get("after", []) if isinstance(attribute_binding.get("create"), dict) else []:
                        if name not in attributes or name == attribute:
                            problems.append(f"at {pointer}/attributes/{attribute}/create/after: {name!r} is no other attribute of the rule {rule['name']!r}")
                    # FBL 0.15, section 14.1: an `ordinal` names one of the body's numberings, and `expand` reads through its prefixes.
                    for slot in [attribute_binding] + attribute_binding.get("or", []):
                        if "ordinal" in slot and slot["ordinal"] not in binding.get("body", {}).get("ordinals", {}):
                            problems.append(f"at {pointer}/attributes/{attribute}/ordinal: `{slot['ordinal']}` is not one of the body's ordinals (FBL 0.15 section 14.1)")
                        if "expand" in slot and "prefixes" not in binding.get("body", {}):
                            problems.append(f"at {pointer}/attributes/{attribute}/expand: a slot with expand needs the body's prefixes (FBL 0.15 section 14.1)")
                    if "gather" in attribute_binding and not (attribute_binding.get("readOnly") or rule.get("readOnly") or binding.get("readOnly")):
                        problems.append(f"at {pointer}/attributes/{attribute}/gather: gather stands only on a read-only attribute binding")
                    if "items" in attribute_binding:
                        problems.extend(items_not_many(binding, rule, attribute, f"{pointer}/attributes/{attribute}/items"))
                    if "split" in attribute_binding:
                        problems.extend(items_not_many(binding, rule, attribute, f"{pointer}/attributes/{attribute}/split", "split"))
                    if "holds" in attribute_binding:
                        problems.extend(holds_problems(binding, rule, attribute, attribute_binding, f"{pointer}/attributes/{attribute}"))
                    for index, slot in enumerate([attribute_binding] + attribute_binding.get("gather", [])):
                        where = f"{pointer}/attributes/{attribute}" + (f"/gather/{index - 1}" if index else "")
                        problems.extend(split_escape_collision(slot, where))
        body = binding.get("body", {})
        recover = body.get("recover") or {}
        if body.get("family") == "grammar" and ("nested" in recover or "unclosed" in recover):
            try:
                reader = GrammarReader(body, path.parent)
            except ReadingProblem as problem:
                problems.append(f"at {base}/body/recover: {problem}")
                continue
            ignored = set(reader.lexer.ignored)
            for terminal in recover.get("unclosed", {}):
                if reader.lexer.named(terminal) not in ignored:
                    problems.append(f"at {base}/body/recover/unclosed: {terminal!r} is not a terminal the grammar ignores")
    return problems


def split_escape_collision(slot, pointer) -> list[str]:
    """FBL 0.13, section 14.1, step 6: a slot's `split` holds neither character of its `escape`, so that cutting a value
    before its escapes are resolved gives the items cutting after would."""
    if "split" not in slot or "escape" not in slot:
        return []
    held = [c for c in (slot["escape"]["with"], slot["escape"]["quote"]) if c in slot["split"]]
    return [f"at {pointer}/split: holds {c!r}, a character of the slot's escape" for c in held]


def holds_problems(binding, rule, attribute, attribute_binding, pointer) -> list[str]:
    """FBL 0.18, section 14.1, step 6: `holds` stands only in a binding of the grammar family (the schema keeps it to an
    attribute binding's own `{node}` slot, from beside the options that read another value); a writable one has `create`
    with `emit` and without `pad`; and its attribute is a single-valued `bool` in the tool type's specification, the
    attribute a `typeMap` maps it to included, checked against each specification of an origin the binding claims that
    is read through FBL, as items_not_many checks `items`."""
    problems = []
    if binding.get("body", {}).get("family") != "grammar":
        problems.append(f"at {pointer}/holds: holds stands only in a binding of the grammar family (FBL 0.18 section 14.1)")
    writable = not (attribute_binding.get("readOnly") or rule.get("readOnly") or binding.get("readOnly"))
    create = attribute_binding.get("create")
    if writable and not (isinstance(create, dict) and "emit" in create):
        problems.append(f"at {pointer}/holds: a writable flag needs a create with emit to write its node (FBL 0.18 section 14.1)")
    if isinstance(create, dict) and create.get("pad"):
        problems.append(f"at {pointer}/create/pad: a flag is never padded (FBL 0.18 section 14.1)")
    for origin in binding.get("claims", {}).get("origins", []):
        specification = ToolTypes.of(origin)
        if not specification or specification.get("persistence", {}).get("format") != "fbl":
            continue
        declared = ToolType(specification).attribute_type(rule["type"], attribute)
        if declared and (declared.get("many") or declared.get("type") != "bool"):
            problems.append(f"at {pointer}/holds: holds stands only on a single-valued bool attribute, and {origin} declares {attribute!r} of {rule['type']!r} otherwise")
    return problems


def items_not_many(binding, rule, attribute, pointer, construct="items") -> list[str]:
    """FBL 0.12, section 14.1, step 6: an attribute binding with `items` (FBL 0.13: or `split`) binds an attribute that is `many` in the tool
    type's specification, the attribute a `typeMap` maps it to included. It is checked against each specification of
    an origin the binding claims that is read through FBL, since that is the one loaded with the binding; one read
    by a plugin, or a rule type or attribute the specification does not declare, says nothing."""
    problems = []
    for origin in binding.get("claims", {}).get("origins", []):
        specification = ToolTypes.of(origin)
        if not specification or specification.get("persistence", {}).get("format") != "fbl":
            continue
        declared = ToolType(specification).attribute_type(rule["type"], attribute)
        if declared and not declared.get("many"):
            problems.append(f"at {pointer}: {construct} stands only on a many attribute, and {origin} declares {attribute!r} of {rule['type']!r} single-valued")
    return problems


# The names DISL section 2.2 reserves: the built-in fields of an element in CEL, and CEL's keywords. An attribute
# with one of them would be shadowed by the field, so a host refuses the specification.
DISL_RESERVED = {
    "id", "type", "kind", "parent", "children", "descendants", "ancestors", "incoming", "outgoing", "source", "target",
    "sourcePort", "targetPort", "ports", "owner", "view", "diagram", "self", "value", "item", "index", "env", "old",
    "event", "detail",
    "in", "as", "break", "const", "continue", "else", "for", "function", "if", "import", "let", "loop", "package",
    "namespace", "return", "var", "void", "while", "true", "false", "null",
}


def resolve_disl(document) -> list[str]:
    """Checks the names DISL 0.4's constructs refer to (DISL section 14.1) and returns a problem per unresolved name,
    each with the JSON Pointer of where it is used."""
    problems = []
    metamodel = document.get("metamodel", {})
    types, enums = metamodel.get("types", {}), metamodel.get("enums", {})
    for section in ("types", "relations"):
        for type_name, declaration in metamodel.get(section, {}).items():
            for attribute in declaration.get("attributes", {}):
                if attribute in DISL_RESERVED or attribute[:1] in ("_", "$"):
                    problems.append(f"at /metamodel/{section}/{type_name}/attributes/{attribute}: {attribute!r} is a reserved name (DISL section 2.2)")
    for attribute in metamodel.get("diagram", {}).get("attributes", {}):
        if attribute in DISL_RESERVED or attribute[:1] in ("_", "$"):
            problems.append(f"at /metamodel/diagram/attributes/{attribute}: {attribute!r} is a reserved name (DISL section 2.2)")

    def attributes_of(name, seen=()):
        node = types.get(name, {})
        extends = node.get("extends", [])
        inherited = {}
        for parent in [extends] if isinstance(extends, str) else extends:
            if parent not in seen:
                inherited.update(attributes_of(parent, seen + (name,)))
        return {**inherited, **node.get("attributes", {})}

    for type_name, notation in document.get("notation", {}).get("nodes", {}).items():
        for index, compartment in enumerate(notation.get("compartments", [])):
            group_by = compartment.get("groupBy")
            if not group_by:
                continue
            pointer = f"/notation/nodes/{type_name}/compartments/{index}/groupBy/attribute"
            items = compartment.get("items", {})
            item_types = items.get("children") if isinstance(items, dict) else None
            if not item_types:
                problems.append(f"at {pointer}: groupBy needs items that are children of named types")
                continue
            for item_type in item_types:
                attribute = attributes_of(item_type).get(group_by["attribute"])
                if attribute is None:
                    problems.append(f"at {pointer}: the type {item_type!r} has no attribute {group_by['attribute']!r}")
                elif attribute.get("type") not in enums:
                    problems.append(f"at {pointer}: the attribute {group_by['attribute']!r} of {item_type!r} is of type {attribute.get('type')!r}, which is not an enumeration")
                else:
                    for value in group_by.get("collapsed", {}):
                        if value not in enums[attribute["type"]].get("values", {}):
                            problems.append(f"at {pointer[:-len('attribute')]}collapsed/{value}: {attribute['type']!r} has no value {value!r}")
    for name, config in document.get("layout", {}).get("algorithms", {}).items():
        for index, tier in enumerate(config.get("force", {}).get("tiers", [])):
            for type_name in [tier] if isinstance(tier, str) else tier:
                if type_name not in types:
                    problems.append(f"at /layout/algorithms/{name}/force/tiers/{index}: names the type {type_name!r}, which the metamodel does not declare")
    problems += relation_flag_problems(metamodel.get("relations", {}))
    persistence = document.get("persistence", {})
    view = persistence.get("view", {})
    for kind in view.get("bind", {}):
        if persistence.get("format") != "fbl":
            problems.append(f"at /persistence/view/bind/{kind}: view data is bound into a body only with format fbl")
        if kind not in view.get("store", []):
            problems.append(f"at /persistence/view/bind/{kind}: the kind {kind!r} is bound but view.store does not list it")
    return problems


RELATION_FLAGS = {"directed": True, "allowSelfLoops": False, "allowParallel": True}  # the defaults of DISL section 4.9


def relation_flag_problems(relations) -> list[str]:
    """Checks the relation flags of DISL 0.6 (sections 4.7 and 14.1 step 6): each flag a relation type does not state is
    the value of the nearest type of its C3 linearisation that states it, else the 4.9 default; a stated flag only
    narrows every direct supertype's value; and direct supertypes that differ in a flag the type does not state are an
    error. A supertype the metamodel does not declare as a relation type is left to the other checks."""
    problems, linearisations, failed = [], {}, set()

    def parents(name):
        extends = relations.get(name, {}).get("extends", [])
        return [p for p in ([extends] if isinstance(extends, str) else extends) if p in relations]

    def linearise(name, visiting=()):
        if name in linearisations or name in failed:
            return linearisations.get(name)
        if name in visiting:
            failed.add(name)
            problems.append(f"at /metamodel/relations/{name}/extends: the relation type {name!r} is its own supertype (DISL section 4.7)")
            return None
        sequences = []
        for parent in parents(name):
            order = linearise(parent, visiting + (name,))
            if order is None:
                failed.add(name)
                return None
            sequences.append(list(order))
        sequences.append(parents(name))
        result = [name]
        while any(sequences):
            sequences = [s for s in sequences if s]
            head = next((s[0] for s in sequences if not any(s[0] in other[1:] for other in sequences)), None)
            if head is None:
                failed.add(name)
                problems.append(f"at /metamodel/relations/{name}/extends: the supertypes of {name!r} cannot be put in one order (C3, DISL section 4.7)")
                return None
            result.append(head)
            sequences = [s[1:] if s[0] == head else s for s in sequences]
        linearisations[name] = result
        return result

    def effective(name, flag):
        for type_name in linearisations[name]:
            if flag in relations[type_name]:
                return relations[type_name][flag]
        return RELATION_FLAGS[flag]

    for name in relations:
        linearise(name)
    for name, declaration in relations.items():
        if name not in linearisations or any(p not in linearisations for p in parents(name)):
            continue
        for flag in RELATION_FLAGS:
            values = {parent: effective(parent, flag) for parent in parents(name)}
            if flag in declaration:
                stated = declaration[flag]
                for parent, value in values.items():
                    if flag == "directed" and stated != value:
                        problems.append(f"at /metamodel/relations/{name}/{flag}: {name!r} states {flag} {str(stated).lower()}, which differs from the {str(value).lower()} of its supertype {parent!r} (DISL section 4.7)")
                    elif flag != "directed" and stated is True and value is False:
                        problems.append(f"at /metamodel/relations/{name}/{flag}: {name!r} states {flag} true, which widens the false of its supertype {parent!r} (DISL section 4.7)")
            elif len(set(values.values())) > 1:
                given = ", ".join(f"{str(value).lower()} from {parent!r}" for parent, value in values.items())
                problems.append(f"at /metamodel/relations/{name}: {name!r} does not state {flag}, and its supertypes give it differently: {given} (DISL section 4.7)")
    return problems


def type_list(names) -> list:
    """A TypeRefs value, one type or a list of them (DESL section 2.2), as a list."""
    return [names] if isinstance(names, str) else list(names)


def resolve_desl(path: Path, document) -> list[str]:
    """Checks the names a DESL specification's surface and persistence refer to (DESL section 10.1, step 4), for a
    table, (DESL 0.2) a hierarchy or (DESL 0.4) a sections surface, with the types of each mentions facet, the mark of each counter rule and the
    blocks persistence.settings keeps, (DESL 0.5) the attributes a value type's link names, each linkable type's name property and the
    document.id of every binding when persistence.documentId is given, and returns a problem per unresolved name, each with the JSON Pointer of where it
    is used."""
    problems = []
    types = document.get("metamodel", {}).get("types", {})
    type_map = document.get("persistence", {}).get("typeMap", {})

    def attributes_of(name):
        """The attributes of an element type (DESL section 4.5)."""
        return types.get(name, {}).get("attributes", {})

    def children_of(name):
        children = types.get(name, {}).get("children", {})
        allowed = set(children.get("allowed", []))
        for slot in children.get("slots", {}).values():
            allowed.update(slot.get("allowed", []))
        return allowed

    def element_type(name, pointer):
        if name not in types:
            problems.append(f"at {pointer}: names the type {name!r}, which the metamodel does not declare")
            return False
        return True

    def attribute(owner, name, pointer, attributes=None):
        if name is not None and name not in (attributes if attributes is not None else attributes_of(owner)):
            problems.append(f"at {pointer}: the type {owner!r} has no attribute {name!r}")

    surface = document.get("surface", {})
    if surface.get("kind") == "hierarchy":  # DESL 0.2, section 7.7
        levels, entries = surface.get("levels", {}), surface.get("entries", {})
        for role, members in (("levels", levels), ("entries", entries)):
            if element_type(members.get("type"), f"/surface/{role}/type"):
                for part in ("title", "description"):
                    attribute(members["type"], members.get(part), f"/surface/{role}/{part}")
        if levels.get("type") in types:
            for contained in (levels["type"], entries.get("type")):
                if contained in types and contained not in children_of(levels["type"]):
                    problems.append(f"at /surface/levels/type: {contained!r} is not contained in {levels['type']!r}")
        for name, label in surface.get("labels", {}).items():
            for index, owner in enumerate(type_list(label.get("on", []))):
                if element_type(owner, f"/surface/labels/{name}/on/{index}"):
                    attribute(owner, name, f"/surface/labels/{name}")
            options = label.get("options", {})
            if element_type(options.get("type"), f"/surface/labels/{name}/options/type"):
                for part in ("name", "colour"):
                    attribute(options["type"], options.get(part), f"/surface/labels/{name}/options/{part}")
        for role, parts in (("notes", ("about", "kind", "text", "detail", "resolved")), ("filters", ("name", "query"))):
            members = surface.get(role)
            if members and element_type(members.get("type"), f"/surface/{role}/type"):
                for part in parts:
                    attribute(members["type"], members.get(part), f"/surface/{role}/{part}")
        if "collapsed" in surface:
            for members in (levels, entries):
                if members.get("type") in types:
                    attribute(members["type"], surface["collapsed"], "/surface/collapsed")
    elif surface.get("kind") == "sections":  # DESL 0.4, section 7.8
        document_types = {name for name, entry in type_map.items() if entry.get("as") == "document"}
        document_attributes = document.get("metamodel", {}).get("document", {}).get("attributes", {})
        operations = document.get("operations", {})
        seen = set()
        for index, part in enumerate(surface.get("parts", [])):
            pointer = f"/surface/parts/{index}"
            if part.get("id") in seen:
                problems.append(f"at {pointer}/id: a second part has the id {part['id']!r}")
            seen.add(part.get("id"))
            owner = part.get("type")
            if owner in document_types:
                declared = document_attributes
            elif element_type(owner, f"{pointer}/type"):
                declared = attributes_of(owner)
            else:
                continue
            for number, field in enumerate(part.get("fields", [])):
                attribute(owner, field.get("attribute"), f"{pointer}/fields/{number}/attribute", declared)
            if "add" in part and part["add"] not in operations:
                problems.append(f"at {pointer}/add: names the operation {part['add']!r}, which the specification does not declare")
            if "timeStrip" in part:
                at = part["timeStrip"].get("at")
                attribute(owner, at, f"{pointer}/timeStrip/at", declared)
                if at in declared and declared[at].get("type") != "datetime":
                    problems.append(f"at {pointer}/timeStrip/at: {at!r} is a {declared[at].get('type')!r} attribute, and a time strip places its rows at a datetime")
    else:
        columns, cells, views = surface.get("columns", {}), surface.get("cells", {}), surface.get("views", {})
        if element_type(columns.get("type"), "/surface/columns/type"):
            for role in ("name", "valueType", "title", "parent"):
                attribute(columns["type"], columns.get(role), f"/surface/columns/{role}")
            options = columns.get("options")
            if options and element_type(options["type"], "/surface/columns/options/type"):
                if options["type"] not in children_of(columns["type"]):
                    problems.append(f"at /surface/columns/options/type: {options['type']!r} is not contained in {columns['type']!r}")
                for role in ("name", "colour"):
                    attribute(options["type"], options.get(role), f"/surface/columns/options/{role}")
        element_type(surface.get("rows", {}).get("type"), "/surface/rows/type")
        if element_type(cells.get("type"), "/surface/cells/type"):
            attribute(cells["type"], cells.get("column"), "/surface/cells/column")
            if "items" in cells and element_type(cells["items"], "/surface/cells/items") and cells["items"] not in children_of(cells["type"]):
                problems.append(f"at /surface/cells/items: {cells['items']!r} is not contained in {cells['type']!r}")
        if element_type(views.get("type"), "/surface/views/type"):
            attribute(views["type"], views.get("name"), "/surface/views/name")
            attribute("the document", views.get("active"), "/surface/views/active", document.get("metamodel", {}).get("document", {}).get("attributes", {}))
            for role, name in views.get("settings", {}).items():
                element_type(name, f"/surface/views/settings/{role}")
        for name, value_type in surface.get("valueTypes", {}).items():
            holder = cells.get("items") if value_type.get("many") else cells.get("type")
            if holder in types:
                attribute(holder, value_type.get("key"), f"/surface/valueTypes/{name}/key")
            for target in value_type.get("converts", {}):
                if target not in surface.get("valueTypes", {}):
                    problems.append(f"at /surface/valueTypes/{name}/converts: names the value type {target!r}, which the surface does not declare")
            link = value_type.get("link")
            if link is not None and columns.get("type") in types:  # DESL 0.5, section 7.5.1
                for role in ("target", "limit", "backlinkName"):
                    attribute(columns["type"], link.get(role), f"/surface/valueTypes/{name}/link/{role}")
                target_attribute = attributes_of(columns["type"]).get(link.get("target"), {})
                if target_attribute and target_attribute.get("type") != "link":
                    problems.append(f"at /surface/valueTypes/{name}/link/target: {link['target']!r} is a {target_attribute.get('type')!r} attribute, and a relation's target is a link")
                key_attribute = attributes_of(holder).get(value_type.get("key"), {}) if holder in types else {}
                if key_attribute and key_attribute.get("type") != "link":
                    problems.append(f"at /surface/valueTypes/{name}/key: {value_type['key']!r} is a {key_attribute.get('type')!r} attribute, and the cells of a value type with link hold links")
    for type_name, declaration in types.items():  # DESL 0.2: what a mentions facet may name (section 4.3)
        for name, declared in declaration.get("attributes", {}).items():
            for index, target in enumerate(type_list(declared.get("mentions", {}).get("types", []))):
                element_type(target, f"/metamodel/types/{type_name}/attributes/{name}/mentions/types/{index}")
    for type_name, declaration in types.items():  # DESL 0.5: the name property of a linkable type (section 4.5)
        linkable = declaration.get("linkable")
        if isinstance(linkable, dict):
            attribute(type_name, linkable.get("nameProperty"), f"/metamodel/types/{type_name}/linkable/nameProperty")
    document_attributes = document.get("metamodel", {}).get("document", {}).get("attributes", {})
    for type_name, rule in document.get("persistence", {}).get("ids", {}).get("types", {}).items():
        if rule.get("strategy") == "counter" and rule.get("mark") not in document_attributes:
            problems.append(f"at /persistence/ids/types/{type_name}/mark: names no attribute of the document: {rule.get('mark')!r}")
    settings = document.get("persistence", {}).get("settings", {})
    for name, setting in settings.items():  # DESL 0.2, section 5.5
        pointer = f"/persistence/settings/{name}"
        if "type" in setting and element_type(setting["type"], f"{pointer}/type"):
            for part in ("key", "value"):
                attribute(setting["type"], setting.get(part), f"{pointer}/{part}")
        for index, owner in enumerate(type_list(setting.get("of", []))):
            if element_type(owner, f"{pointer}/of/{index}"):
                attribute(owner, setting.get("attribute"), f"{pointer}/attribute")
    for index, reference in enumerate(document.get("persistence", {}).get("bindings", [])):
        pointer = f"/persistence/bindings/{index}"
        file, _, binding_name = reference.partition("#")
        target = (path.parent / file).resolve() if file else path
        if not target.is_file():
            problems.append(f"at {pointer}: the FBL document {file!r} does not exist")
            continue
        binding = json.loads(target.read_text(encoding="utf-8")).get("bindings", {}).get(binding_name)
        if binding is None:
            problems.append(f"at {pointer}: {file!r} has no binding {binding_name!r}")
            continue
        for kind in ("elements", "relations"):
            for rule in binding.get(kind, []):
                if rule["type"] not in types and rule["type"] not in type_map:
                    problems.append(f"at {pointer}: the rule {rule['name']!r} produces the type {rule['type']!r}, which neither the metamodel nor the type map declares")
        if "documentId" in document.get("persistence", {}) and "id" not in binding.get("document", {}):  # DESL 0.5, section 5.3.6
            problems.append(f"at {pointer}: persistence.documentId is given, and the binding {reference!r} declares no document.id (FBL section 17.2)")
        declared_blocks = binding.get("registration", {}).get("blocks", {})
        for name in settings:
            if name not in declared_blocks:
                problems.append(f"at /persistence/settings/{name}: the binding {reference!r} declares no registration block {name!r}")
    return problems


def expected_reference(path: Path, document) -> tuple[str | None, list[str], str | None]:
    """Returns the schema reference to validate against, the deprecated aliases used, and a problem, if any."""
    aliases = []
    by_extension = CURRENT_EXTENSIONS.get(path.suffix)
    if path.suffix in ALIAS_EXTENSIONS:
        by_extension = ALIAS_EXTENSIONS[path.suffix]
        aliases.append(f"extension {path.suffix}")
    fields = document if isinstance(document, dict) else {}
    declared = fields.get("$schema")
    by_schema = None
    if declared:
        declared = current_address(declared)
        base, hash_, fragment = declared.partition("#")
        current = PREVIOUS_SCHEMA_IDS.get(base, base) + hash_ + fragment
        by_schema = ALIAS_SCHEMAS.get(declared, current)
        if declared in ALIAS_SCHEMAS:
            aliases.append(f"$schema {declared}")
    by_version = None
    for key, reference in ALIAS_VERSION_KEYS.items():
        if key in fields:
            aliases.append(f"version key {key!r}")
            by_version = reference
    for key, reference in CURRENT_VERSION_KEYS.items():
        if key in fields:
            by_version = by_version or reference
    reference = by_extension or by_schema or by_version
    if reference is None:
        return None, aliases, "names no schema ($schema, extension or version key)"
    if by_schema and by_schema != reference:
        return None, aliases, f"$schema {declared!r} does not match the schema its extension requires ({reference})"
    if reference == DED and fields.get("designer") in DESIGNERS:
        reference = DESIGNERS[fields["designer"]]
    if reference.partition("#")[0] not in schemas:
        return None, aliases, f"schema {reference!r} is not in this repository"
    return reference, aliases, None


failures = 0
reading = {}  # what reading each requirement document reports (requirements_from_markdown), by its path
examples = [p for folder in folders for p in sorted(folder.rglob("*")) if is_example(p)]
for path in examples:
    name = path.relative_to(repository).as_posix()
    legacy = "legacy" in path.relative_to(repository).parts
    refused_fbl = root / "fbl" / "refused" in path.parents  # FBL 0.8: bindings that a check of section 14.1 must refuse
    refused_disl = root / "disl" / "refused" in path.parents  # DISL 0.6: specifications that a check of section 14.1 must refuse
    refused = refused_fbl or refused_disl
    if path.suffix == ".adp":
        document, problem = parse_registration(path.read_bytes())
        reference, aliases = FBL_REGISTRATION, []
    elif path.suffix in (".yaml", ".yml", ".xml", ".md"):
        try:
            if path.suffix == ".xml":
                document = knowledge_from_xml(path.read_text(encoding="utf-8"))
            elif path.suffix == ".md":
                document = definition_from_markdown(path.read_text(encoding="utf-8"))
                if document["designer"] == "etalii/hierarchical-requirement":  # read whole, by its designer type's reader
                    document, reading[path] = requirements_from_markdown(path.read_text(encoding="utf-8"))
                elif document["designer"] == "etalii/post-incident-review":
                    document, reading[path] = reviews_from_markdown(path.read_text(encoding="utf-8"))
                elif document["designer"] == "etalii/prompt-queue":
                    document, reading[path] = queues_from_markdown(path.read_text(encoding="utf-8"))
            else:
                import yaml  # only the designers' examples need it

                document = yaml.safe_load(path.read_text(encoding="utf-8"))
        except Exception as error:  # noqa: BLE001 - any parse error fails the example
            print(f"FAIL {name}: not readable: {error}")
            failures += 1
            continue
        reference, aliases, problem = expected_reference(path, document)
    else:
        try:
            document = json.loads(path.read_text(encoding="utf-8"))
        except ValueError as error:
            print(f"FAIL {name}: not JSON: {error}")
            failures += 1
            continue
        if path.name == "fixture.json" and is_fbl_file(path):
            reference, aliases, problem = FBL_FIXTURE, [], None
        else:
            reference, aliases, problem = expected_reference(path, document)
    if problem:
        print(f"FAIL {name}: {problem}")
        failures += 1
        continue
    if aliases and not legacy:
        print(f"FAIL {name}: deprecated alias outside a legacy/ folder: {', '.join(aliases)}")
        failures += 1
        continue
    validator = Draft202012Validator({"$ref": reference}, registry=registry)
    errors = sorted(validator.iter_errors(document), key=lambda e: list(e.absolute_path))
    if errors:
        failures += 1
        print(f"FAIL {name}: {len(errors)} error(s)" + (f" (a {'binding' if refused_fbl else 'specification'} in refused/ must be valid against the schema and refused by section 14.1)" if refused else ""))
        for error in errors[:10]:
            location = "/".join(str(part) for part in error.absolute_path) or "(root)"
            print(f"  at {location}: {error.message}")
    elif reference == FBL_FIXTURE and (problem := replay_fixture(path, document) or check_yaml_stream(path, document) or check_reading(path, document)):
        failures += 1
        print(f"FAIL {name}: {problem}")
    elif reference == KNOWLEDGE and (problems := check_knowledge(document)):
        failures += 1
        print(f"FAIL {name}: {len(problems)} finding(s) on reading")
        for problem in problems[:10]:
            print(f"  {problem}")
    elif reference in (HIERARCHICAL_REQUIREMENT, POST_INCIDENT_REVIEW, PROMPT_QUEUE) and (problems := reading.get(path)):
        failures += 1
        print(f"FAIL {name}: {len(problems)} finding(s) on reading")
        for problem in problems[:10]:
            print(f"  {problem}")
    elif refused_disl and reference == DISL:
        if problems := resolve_disl(document):
            print(f"ok   {name} (refused, as a specification in refused/ must be: {problems[0]})")
        else:
            failures += 1
            print(f"FAIL {name}: a specification in refused/ must be refused by a check of DISL section 14.1, and this one is accepted")
    elif refused_disl:
        failures += 1
        print(f"FAIL {name}: only DISL specifications belong in specifications/disl/refused/")
    elif refused and reference == FBL:
        if problems := resolve_names(document) + check_constants(document) + check_origins(document) + check_members(document) + check_grammar_family(path, document):
            print(f"ok   {name} (refused, as a binding in refused/ must be: {problems[0]})")
        else:
            failures += 1
            print(f"FAIL {name}: a binding in refused/ must be refused by a check of FBL section 14.1, and this one is accepted")
    elif reference in (FBL, DESL, DISL) and (problems := (resolve_names(document) + check_constants(document) + check_origins(document) + check_members(document) + check_grammar_family(path, document) if reference == FBL else resolve_desl(path, document) if reference == DESL else resolve_disl(document))):
        failures += 1
        print(f"FAIL {name}: {len(problems)} name problem(s)")
        for problem in problems[:10]:
            print(f"  {problem}")
    else:
        via = f" (legacy fixture, read through: {', '.join(aliases)})" if aliases else ""
        print(f"ok   {name}{via}")

# The fixtures under a folder named '*-equivalence' read the same model in different formats: what each reads must be
# the same.
for folder in sorted((root / "fbl" / "fixtures").glob("*-equivalence")):
    reads = {p.relative_to(repository).as_posix(): json.loads(p.read_text(encoding="utf-8")).get("read") for p in sorted(folder.rglob("fixture.json"))}
    first = next(iter(reads.values()), None)
    differing = [name for name, read in reads.items() if read != first]
    if len(reads) < 2 or differing:
        failures += 1
        print(f"FAIL {folder.relative_to(repository).as_posix()}: " + (f"reads differently in {', '.join(differing)}" if differing else "an equivalence needs two fixtures or more"))
    else:
        print(f"ok   {folder.relative_to(repository).as_posix()}: {len(reads)} fixtures read the same {len(first.get('elements', []))} elements")

# A diagram type whose file has a JSON Schema beside its definition (definitions/diagrams/<name>.schema.json) shows a
# complete file in its companion <name>.md, in the first YAML block that starts with the schema's header key; that
# example must be valid. YAML is read without turning moments into timestamps, as the format's binding reads them.
def yaml_without_timestamps(text: str):
    import yaml

    class Loader(yaml.SafeLoader):
        pass

    Loader.yaml_implicit_resolvers = {
        first: [(tag, pattern) for tag, pattern in resolvers if tag != "tag:yaml.org,2002:timestamp"]
        for first, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
    }
    return yaml.load(text, Loader=Loader)  # noqa: S506 - a SafeLoader subclass


# (FBL 0.23, section 17) Links between documents. The folder specifications/fbl/fixtures/links-workspace/ is one
# workspace: its documents are read for their document ids, their elements and the links they hold, every link is
# resolved as section 17.3 says and rewritten as section 17.4 says, and the result is compared with its conformance.json.
LINK_ID = r"(?:[^#$%.=@\x00-\x1f\x7f]|%[0-9A-Fa-f]{2})"
LINK_FILE = r"(?:[^#%\x00-\x1f\x7f]|%[0-9A-Fa-f]{2})"
LINK_TEXT = r"(?:[^%\x00-\x1f\x7f]|%[0-9A-Fa-f]{2})"
LINK_PATTERN = re.compile(
    rf"^\$(?P<document_id>{LINK_ID}+)@(?P<document_name>{LINK_FILE}+)"
    rf"(?:#(?P<element_id>{LINK_ID}+)(?:\.(?P<name_prop>{LINK_ID}+))?(?:=(?P<name>{LINK_TEXT}*))?)?$"
)
LINK_RESERVED = {"document_id": "$@#.=%", "document_name": "#%", "element_id": "$@#.=%", "name_prop": "$@#.=%", "name": "%"}


def link_unescape(part):
    if part is None:
        return None
    return re.sub(rb"%([0-9A-Fa-f]{2})", lambda m: bytes([int(m.group(1), 16)]), part.encode("utf-8")).decode("utf-8")


def link_escape(part, reserved):
    return "".join("".join(f"%{b:02X}" for b in c.encode("utf-8")) if c in reserved else c for c in part)


def link_parse(text):
    match = LINK_PATTERN.match(text) if isinstance(text, str) else None
    if not match:
        return None
    return {key: link_unescape(value) for key, value in match.groupdict().items()}


def link_format(parts):
    text = f"${link_escape(parts['document_id'], LINK_RESERVED['document_id'])}@{link_escape(parts['document_name'], LINK_RESERVED['document_name'])}"
    if parts.get("element_id") is not None:
        text += f"#{link_escape(parts['element_id'], LINK_RESERVED['element_id'])}"
        if parts.get("name_prop") is not None:
            text += f".{link_escape(parts['name_prop'], LINK_RESERVED['name_prop'])}"
        if parts.get("name") is not None:
            text += f"={link_escape(parts['name'], LINK_RESERVED['name'])}"
    return text


def links_read_document(path, name_properties):
    """A document of the workspace as the index sees it: its id, its elements ({id: [attributes]}), its name property
    and the links it holds ([(holder, text)])."""
    elements, links, document_id = {}, [], None
    if path.suffix == ".mm":
        tree = ElementTree.parse(path)
        root_node = tree.getroot().find("node")
        for attribute in root_node.findall("attribute") if root_node is not None else []:
            if attribute.get("NAME") == "adp-id":
                document_id = attribute.get("VALUE")
        for node in tree.getroot().iter("node"):
            elements.setdefault(node.get("ID"), []).append({"text": node.get("TEXT", "")})
            for attribute in node.findall("attribute"):
                if attribute.get("NAME") == "adp-link":
                    links.append((node.get("ID"), attribute.get("VALUE")))
        return document_id, elements, "text", links
    data = yaml_without_timestamps(path.read_text(encoding="utf-8"))
    document_id = data.get("id")
    if "designer" in data:  # a knowledge file: rows named by the title property
        title = next((p for p in data.get("properties", []) if p.get("title")), None)
        for row in data.get("rows", []):
            attributes = {}
            for cell in row.get("cells", []):
                prop = next((p for p in data.get("properties", []) if p.get("id") == cell.get("property")), None)
                if prop is not None and "text" in cell:
                    attributes[prop["name"]] = cell["text"]
            elements.setdefault(row.get("id"), []).append(attributes)
            for cell in row.get("cells", []):  # spec 089: a relation cell holds links
                for item in cell.get("rows", []):
                    if str(item.get("row", "")).startswith("$"):
                        links.append((f"{row.get('id')}/{cell.get('property')}", item["row"]))
        for prop in data.get("properties", []):  # spec 089: a relation's target is a link without an element
            if str(prop.get("target", "")).startswith("$"):
                links.append((prop.get("id"), prop["target"]))
        return document_id, elements, title["name"] if title else None, links
    for entry in data.get("elements", []):
        elements.setdefault(entry.get("id"), []).append({k: v for k, v in entry.items() if isinstance(v, str)})
        if "link" in entry:
            links.append((entry.get("id"), entry["link"]))
    return document_id, elements, name_properties.get(path.suffix), links


def links_resolve(text, index):
    """Section 17.3: (finding, None, None) or (None, path, element attributes)."""
    parts = link_parse(text)
    if parts is None:
        return "link.malformed", None, None, None
    candidates = [p for p, d in index.items() if d["id"] == parts["document_id"]]
    if len(candidates) != 1:
        pool = candidates if candidates else list(index)
        candidates = [p for p in pool if p.name == parts["document_name"]]
        if len(candidates) > 1:
            return "link.ambiguous-document", sorted(candidates), None, parts
        if not candidates:
            return "link.broken-document", None, None, parts
    target = candidates[0]
    if parts["element_id"] is None:
        return None, target, None, parts
    holders = index[target]["elements"].get(parts["element_id"], [])
    if not holders:
        return "link.broken-element", None, None, parts
    if len(holders) > 1:
        return "link.ambiguous-document", [target], None, parts
    return None, target, holders[0], parts


def links_rewrite(parts, target, attributes, index):
    """Section 17.4, step 4: the link's text after load-time validation."""
    document = index[target]
    rewritten = dict(parts, document_id=document["id"], document_name=target.name)
    if rewritten["element_id"] is not None:
        if rewritten["name_prop"] is not None and rewritten["name_prop"] not in attributes:
            rewritten["name_prop"] = document["nameProperty"]
        rewritten["name"] = attributes.get(rewritten["name_prop"] or document["nameProperty"], "")
    return link_format(rewritten)


def knowledge_link_to(path, data, row_id):
    """The link a converted relation cell holds to a row of the knowledge file at `path` (knowledge.md, section 5):
    named by its title property's name and value, or by id alone when the file has no such row."""
    title = next((p for p in data.get("properties", []) if p.get("title")), None)
    for row in data.get("rows", []):
        if row.get("id") == row_id:
            for cell in row.get("cells", []):
                if title is not None and cell.get("property") == title.get("id") and "text" in cell:
                    return link_format({"document_id": data["id"], "document_name": path.name, "element_id": row_id, "name_prop": title["name"], "name": cell["text"]})
    return link_format({"document_id": data["id"], "document_name": path.name, "element_id": row_id})


def knowledge_old_relations(files):
    """The relations of the workspace still in the form before links: (target path, counterpart id) of each."""
    named = set()
    for path, data in files.items():
        for prop in data.get("properties", []):
            if prop.get("type") == "relation" and "target" in prop and not str(prop["target"]).startswith("$") and "counterpart" in prop:
                named.add(((path.parent / prop["target"]).resolve() if prop["target"] != "." else path.resolve(), prop["counterpart"]))
    return named


def knowledge_convert(path, files, new_id):
    """The conversion on load of a knowledge file made before links (knowledge.md, section 5; spec 089, FR-026, R9):
    the file's own id first; then each relation whose target has an id, its target and its cells, as links, and its
    counterpart's name as backlinkName; a counterpart that no unconverted relation names any more is removed. `files`
    holds every knowledge file of the workspace, read only, by path; the converted file is returned and none is written."""
    data = copy.deepcopy(files[path])
    if "id" not in data:
        data = {**{k: v for k, v in data.items() if k in ("ded", "designer")}, "id": new_id, **{k: v for k, v in data.items() if k not in ("ded", "designer")}}
        data["ded"] = "0.3"
    converted = {**files, path: data}
    names_left = knowledge_old_relations({p: d for p, d in files.items() if p != path})
    properties = []
    for prop in data.get("properties", []):
        if prop.get("computed") and (path.resolve(), prop.get("id")) not in names_left:
            continue  # its relation is converted: the target now computes the column from backlinks
        if prop.get("type") == "relation" and "target" in prop and not str(prop["target"]).startswith("$"):
            target_path = path if prop["target"] == "." else next((p for p in files if p.resolve() == (path.parent / prop["target"]).resolve()), None)
            target = converted.get(target_path) if target_path is not None else None
            if target is not None and "id" in target:
                counterpart = next((q for q in target.get("properties", []) if q.get("id") == prop.get("counterpart")), None)
                prop = {k: v for k, v in prop.items() if k != "counterpart"}
                prop["target"] = link_format({"document_id": target["id"], "document_name": target_path.name})
                if counterpart is not None:
                    order = list(prop)
                    at = order.index("limit") + 1 if "limit" in order else order.index("target") + 1
                    prop = dict([*list(prop.items())[:at], ("backlinkName", counterpart["name"]), *list(prop.items())[at:]])
                for row in data.get("rows", []):
                    for cell in row.get("cells", []):
                        if cell.get("property") == prop.get("id"):
                            cell["rows"] = [{"row": knowledge_link_to(target_path, target, item["row"])} for item in cell.get("rows", [])]
        properties.append(prop)
    data["properties"] = properties
    return data


def check_knowledge_conversions(folder, conformance):
    """Each conversion conformance.json lists: the file converted with the id its load gives it equals the file it
    names, every related row kept (spec 089, SC-004)."""
    problems = []
    files = {}
    for path in sorted(folder.rglob("*.yaml")):
        data = yaml_without_timestamps(path.read_text(encoding="utf-8"))
        if isinstance(data, dict) and data.get("designer") == "etalii/knowledge":
            files[path] = data
    for case in conformance.get("conversions", []):
        got = knowledge_convert(folder / case["in"], files, case.get("id"))
        expected = yaml_without_timestamps((folder / case["after"]).read_text(encoding="utf-8"))
        if json.dumps(got) != json.dumps(expected):
            problems.append(f"converting {case['in']} ({case.get('case', '')}) does not give {case['after']}: {json.dumps(got)[:300]}")
    return problems


def check_links_workspace(folder):
    problems = []
    conformance = json.loads((folder / "conformance.json").read_text(encoding="utf-8"))
    documents = {}
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix in (".tml", ".dgr", ".mm", ".yaml")):
        document_id, elements, name_property, links = links_read_document(path, conformance["nameProperties"])
        documents[path] = {"id": document_id, "elements": elements, "nameProperty": name_property, "links": links}
    without_id = sorted(p.relative_to(folder).as_posix() for p, d in documents.items() if d["id"] is None)
    if without_id != sorted(conformance.get("withoutId", [])):
        problems.append(f"documents without an id are {without_id}, conformance.json says {sorted(conformance.get('withoutId', []))}")
    index = {p: d for p, d in documents.items() if d["id"] is not None}
    held = {(p.relative_to(folder).as_posix(), holder, text) for p, d in documents.items() for holder, text in d["links"]}
    expected = {(case["in"], case["at"], case["link"]) for case in conformance["links"]}
    for missing in sorted(held - expected):
        problems.append(f"{missing[0]} holds {missing[2]!r} at {missing[1]}, which conformance.json does not list")
    for extra in sorted(expected - held):
        problems.append(f"conformance.json lists {extra[2]!r} at {extra[1]} in {extra[0]}, which the document does not hold")
    for case in conformance["links"]:
        finding, target, attributes, parts = links_resolve(case["link"], index)
        where = f"{case['in']} at {case['at']} ({case.get('case', case['link'])})"
        if finding != case.get("finding"):
            problems.append(f"{where}: resolving gives {finding or 'a target'}, conformance.json says {case.get('finding') or 'a target'}")
            continue
        if finding == "link.ambiguous-document" and "candidates" in case:
            got = sorted(p.relative_to(folder).as_posix() for p in target)
            if got != case["candidates"]:
                problems.append(f"{where}: the candidates are {got}, conformance.json says {case['candidates']}")
        if finding is None:
            got = target.relative_to(folder).as_posix()
            if got != case["target"] or parts["element_id"] != case.get("element"):
                problems.append(f"{where}: resolves to {got}#{parts['element_id']}, conformance.json says {case['target']}#{case.get('element')}")
            elif links_rewrite(parts, target, attributes, index) != case["after"]:
                problems.append(f"{where}: after load the link is {links_rewrite(parts, target, attributes, index)!r}, conformance.json says {case['after']!r}")
    problems.extend(check_knowledge_conversions(folder, conformance))
    problems.extend(check_mindmap_linked_text(folder))
    return problems


def check_mindmap_linked_text(folder):
    """Spec 089, research R7: a linked node's TEXT is the name its link caches, so Freeplane shows what ADP shows."""
    problems = []
    for path in sorted(folder.rglob("*.mm")):
        for node in ElementTree.parse(path).getroot().iter("node"):
            for attribute in node.findall("attribute"):
                if attribute.get("NAME") != "adp-link":
                    continue
                parts = link_parse(attribute.get("VALUE", ""))
                if parts is not None and parts.get("name") is not None and node.get("TEXT") != parts["name"]:
                    problems.append(f"{path.relative_to(folder).as_posix()} at {node.get('ID')}: TEXT is {node.get('TEXT')!r}, the link caches {parts['name']!r}")
    return problems


def check_links_example(folder):
    """Spec 089, T056: the worked workspace for readers. Every link resolves and is current, so loading any of its
    documents rewrites nothing; the knowledge file is valid against its schema; each linked node's TEXT is its name."""
    problems = []
    name_properties = {".tml": "label", ".dgr": "label", ".mm": "text", ".yaml": "title"}
    documents = {}
    for path in sorted(p for p in folder.rglob("*") if p.is_file() and p.suffix in name_properties):
        document_id, elements, name_property, links = links_read_document(path, name_properties)
        documents[path] = {"id": document_id, "elements": elements, "nameProperty": name_property, "links": links}
        if document_id is None:
            problems.append(f"{path.relative_to(folder).as_posix()} has no document id")
    kinds = sorted({p.suffix for p in documents})
    if kinds != sorted(name_properties):
        problems.append(f"the workspace holds the kinds {kinds}, not one document of each of the four tool types")
    for path, document in documents.items():
        targets = set()
        for holder, text in document["links"]:
            finding, target, attributes, parts = links_resolve(text, documents)
            where = f"{path.relative_to(folder).as_posix()} at {holder}"
            if finding is not None:
                problems.append(f"{where}: {text!r} gives {finding}")
                continue
            targets.add(target.suffix)
            rewritten = links_rewrite(parts, target, attributes, documents)
            if rewritten != text:
                problems.append(f"{where}: {text!r} would be rewritten to {rewritten!r} on load")
        others = sorted(set(name_properties) - {path.suffix} - targets)
        if path.suffix != ".yaml" and others:
            problems.append(f"{path.relative_to(folder).as_posix()} links no document of the kinds {others}")
    for path in documents:
        if path.suffix == ".yaml":
            schema = json.loads((repository / "definitions" / "designers" / "knowledge.schema.json").read_text(encoding="utf-8"))
            for error in Draft202012Validator(schema, registry=registry).iter_errors(yaml_without_timestamps(path.read_text(encoding="utf-8"))):
                problems.append(f"{path.relative_to(folder).as_posix()} at {'/'.join(str(part) for part in error.absolute_path) or '(root)'}: {error.message}")
    problems.extend(check_mindmap_linked_text(folder))
    return problems


links_example = root / "fbl" / "links-example"
if links_example.is_dir():
    example_problems = check_links_example(links_example)
    example_name = links_example.relative_to(repository).as_posix()
    if example_problems:
        failures += 1
        print(f"FAIL {example_name}: {len(example_problems)} link problem(s)")
        for problem in example_problems[:10]:
            print(f"  {problem}")
    else:
        print(f"ok   {example_name}: every document links the other kinds, and every link resolves and is current")

for links_folder in sorted((root / "fbl" / "fixtures").glob("links-*")):
    links_problems = check_links_workspace(links_folder)
    links_name = links_folder.relative_to(repository).as_posix()
    if links_problems:
        failures += 1
        print(f"FAIL {links_name}: {len(links_problems)} link problem(s)")
        for problem in links_problems[:10]:
            print(f"  {problem}")
    else:
        print(f"ok   {links_name}: links resolve and rewrite, and knowledge files convert, as conformance.json says")

for schema_path in sorted((repository / "definitions" / "diagrams").glob("*.schema.json")):
    companion = schema_path.with_name(schema_path.name.removesuffix(".schema.json") + ".md")
    name = companion.relative_to(repository).as_posix()
    file_schema = json.loads(schema_path.read_text(encoding="utf-8"))
    header = next(iter(file_schema.get("required", [])), None)
    blocks = companion.read_text(encoding="utf-8").split("```yaml\n")[1:] if companion.is_file() else []
    example = next((block.split("```", 1)[0] for block in blocks if header and block.startswith(header + ":")), None)
    if example is None:
        failures += 1
        print(f"FAIL {name}: shows no complete file starting with {header!r} for {schema_path.name}")
        continue
    errors = sorted(Draft202012Validator(file_schema, registry=registry).iter_errors(yaml_without_timestamps(example)), key=lambda e: list(e.absolute_path))
    if errors:
        failures += 1
        print(f"FAIL {name}: its example has {len(errors)} error(s) against {schema_path.name}")
        for error in errors[:10]:
            print(f"  at {'/'.join(str(part) for part in error.absolute_path) or '(root)'}: {error.message}")
    else:
        print(f"ok   {name}: its example is valid against {schema_path.name}")

# A diagram type's worked examples (definitions/diagrams/examples/) are files of the extension its specification names
# (language.fileExtension); each is valid against the type's file schema, where the type has one beside it.
diagram_folder = repository / "definitions" / "diagrams"
file_schemas = {}
for specification in sorted(diagram_folder.glob("*.dis")):
    extension = json.loads(specification.read_text(encoding="utf-8")).get("language", {}).get("fileExtension")
    schema_path = specification.with_suffix(".schema.json")
    if extension and schema_path.is_file():
        file_schemas["." + extension] = schema_path
SHARED_EXTENSIONS = {".yaml", ".yml", ".json", ".xml", ".md", ".txt"}
# A diagram type is named from its origin (definitions/diagrams/README.md, Naming): its language id is the origin with
# the slash a dot, behind net.etalii.adp. And none of its bindings claims one extension twice.
for specification in sorted(diagram_folder.glob("*.dis")):
    name = specification.relative_to(repository).as_posix()
    language = json.loads(specification.read_text(encoding="utf-8")).get("language", {})
    origin, language_id = language.get("origin"), language.get("id")
    if origin and language_id != "net.etalii.adp." + origin.replace("/", "."):
        failures += 1
        print(f"FAIL {name}: its language id {language_id!r} is not named from its origin {origin!r} (net.etalii.adp.{origin.replace('/', '.')})")
    binding = specification.with_suffix(".fbl")
    if binding.is_file():
        for binding_name, declared in json.loads(binding.read_text(encoding="utf-8")).get("bindings", {}).items():
            extensions = declared.get("claims", {}).get("extensions", [])
            for extension in sorted({e for e in extensions if extensions.count(e) > 1}):
                failures += 1
                print(f"FAIL {binding.relative_to(repository).as_posix()}: the binding {binding_name} claims {extension} {extensions.count(extension)} times")
            # A file of a format many tools write is claimed only by its marker (FBL 12.2, 12.3), so that a diagram type
            # never takes every YAML or JSON file of a project (spec 085, FR-003).
            for extension in sorted(set(extensions) & SHARED_EXTENSIONS):
                if not declared.get("claims", {}).get("shared"):
                    failures += 1
                    print(f"FAIL {binding.relative_to(repository).as_posix()}: the binding {binding_name} claims {extension}, which many tools write, without shared and a marker")
for example in sorted((diagram_folder / "examples").glob("*")):
    name = example.relative_to(repository).as_posix()
    schema_path = file_schemas.get(example.suffix)
    if schema_path is None:
        failures += 1
        print(f"FAIL {name}: no diagram type here names {example.suffix!r} and has a file schema to check it against")
        continue
    errors = sorted(Draft202012Validator(json.loads(schema_path.read_text(encoding="utf-8")), registry=registry).iter_errors(yaml_without_timestamps(example.read_text(encoding="utf-8"))), key=lambda e: list(e.absolute_path))
    if errors:
        failures += 1
        print(f"FAIL {name}: {len(errors)} error(s) against {schema_path.name}")
        for error in errors[:10]:
            print(f"  at {'/'.join(str(part) for part in error.absolute_path) or '(root)'}: {error.message}")
    else:
        print(f"ok   {name}: valid against {schema_path.name}")

# ATD, the ADP tool language (spec 035): what a schema alone cannot say about its JSON files. Every findings file,
# trace, conformance fixture, drawing, capability contract and the walk names `atd.schema.json` in `$schema` and is
# validated above; here the refused corpus is checked to be complete, a trace to cover its companion, a fixture's
# files to be there and its splices to turn each step's bytes into the next, and a capability's fixtures to be
# well formed (ATD sections 2.3 to 2.6, contracts/conformance.md).
ATD_SCHEMA = "https://akmeon.net/atd/schema/0.1/atd.schema.json"
atd = root / "atd"


def atd_validator(definition: str):
    return Draft202012Validator({"$ref": f"{ATD_SCHEMA}#/$defs/{definition}"}, registry=registry)


def companion_items(text: str, sections) -> list[tuple[str, str]]:
    """The items of a companion's named sections: each `###` heading and top-level list item, with its id
    `<section-slug>/<n>` and its text (ATD section 2.5)."""
    items = []
    current = None
    level = 0
    count = 0
    fenced = False
    for line in text.splitlines():
        if line.startswith("```"):
            fenced = not fenced
            continue
        if fenced:
            continue
        heading = re.match(r"^(#{1,6})\s+(.*?)\s*$", line)
        if heading:
            depth = len(heading.group(1))
            title = heading.group(2)
            if current is not None and depth <= level:
                current = None
            if title in sections:
                current, level, count = re.sub(r"[^a-z0-9]+", "-", title.lower()).strip("-"), depth, 0
                continue
            if current is not None and depth == 3:
                count += 1
                items.append((f"{current}/{count}", title))
            continue
        item = re.match(r"^[-*+]\s+(.*)$", line) or re.match(r"^[0-9]+[.)]\s+(.*)$", line)
        if current is not None and item:
            count += 1
            items.append((f"{current}/{count}", item.group(1)))
    return items


def check_trace(path: Path) -> list[str]:
    trace = json.loads(path.read_text(encoding="utf-8"))
    problems = []
    description = path.parent / trace["description"]
    if not description.is_file():
        problems.append(f"its description {trace['description']} is not there")
    companion = path.parent / trace["companion"]["file"]
    if not companion.is_file():
        return problems + [f"its companion {trace['companion']['file']} is not there"]
    for report in trace["companion"].get("reports", []):
        if not (path.parent / report).is_file():
            problems.append(f"its companion report {report} is not there")
    text = companion.read_text(encoding="utf-8")
    headings = set(re.findall(r"^#{1,6}\s+(.*?)\s*$", text, re.MULTILINE))
    for section in trace["companion"]["sections"]:
        if section not in headings:
            problems.append(f"the companion has no section {section!r}")
    expected = dict(companion_items(text, set(trace["companion"]["sections"])))
    seen = {}
    for item in trace["items"]:
        seen[item["id"]] = seen.get(item["id"], 0) + 1
        if item["id"] in expected and not expected[item["id"]].startswith(item["text"].rstrip(".")):
            problems.append(f"item {item['id']} is {expected[item['id']]!r} in the companion, not {item['text']!r}")
    for item_id in expected:
        if seen.get(item_id, 0) != 1:
            problems.append(f"the companion's item {item_id} ({expected[item_id]!r}) is traced {seen.get(item_id, 0)} times, not once")
    for item_id in seen:
        if item_id not in expected:
            problems.append(f"the trace names {item_id}, which the companion's sections do not have")
    return problems


def check_conformance(path: Path) -> list[str]:
    fixture = json.loads(path.read_text(encoding="utf-8"))
    folder = path.parent
    problems = []
    if not (folder / fixture["description"]).is_file():
        problems.append(f"its description {fixture['description']} is not there")
    files = list(fixture["inputs"].values())
    for drawing in [fixture.get("drawing")] + [step.get("drawing") for step in fixture.get("steps", [])]:
        if isinstance(drawing, dict) and "$ref" in drawing:
            files.append(drawing["$ref"])
    files += [step["expectFile"] for step in fixture.get("steps", []) if "expectFile" in step]
    for name in files:
        if not (folder / name).is_file():
            problems.append(f"the file {name} it names is not there")
    if problems or "body" not in fixture["inputs"]:
        return problems
    history = [(folder / fixture["inputs"]["body"]).read_bytes()]
    position = 0
    for index, step in enumerate(fixture.get("steps", []), start=1):
        expected = None
        if "expectFile" in step:
            expected = (folder / step["expectFile"]).read_bytes()
        elif "expect" in step:
            expected = step["expect"].encode("utf-8")
        if "refused" in step:
            current = history[position]
        elif "outside" in step:
            # Another writer's edit starts the history afresh: nothing before it can be undone (ATD section 2.3).
            current = expected if expected is not None else history[position]
            history, position = [current], 0
        elif step.get("undo"):
            position -= 1
            if position < 0:
                return problems + [f"step {index} undoes with nothing to undo"]
            current = history[position]
        elif step.get("redo"):
            position += 1
            current = history[position]
        else:
            if "splices" in step:
                current, restored, problem = apply_splices(history[position], step["splices"])
                if problem:
                    return problems + [f"step {index}: {problem}"]
                if restored != history[position]:
                    problems.append(f"step {index}: undoing its splices does not give back the bytes before it")
            else:
                current = expected
            del history[position + 1:]
            history.append(current)
            position += 1
        if expected is not None and current != expected:
            problems.append(f"step {index}: its splices give other bytes than it expects, from byte {first_difference(current, expected)}")
    return problems


def check_capability(folder: Path) -> list[str]:
    problems = []
    contract = json.loads((folder / "contract.json").read_text(encoding="utf-8"))
    if contract["name"] != folder.name:
        problems.append(f"its contract names {contract['name']!r}, not the folder's name")
    if contract["name"].split(".")[0] != contract["extensionPoint"]:
        problems.append(f"its name starts with another extension point than {contract['extensionPoint']!r}")
    for part in ("input", "output"):
        target = contract[part]["$ref"].rpartition("#/$defs/")[2]
        if target not in schemas[ATD_SCHEMA]["$defs"]:
            problems.append(f"its {part} names {target!r}, which atd.schema.json does not define")
    validator = atd_validator("CapabilityFixture")
    # A fixture's input and output are its contract's: each is checked against the `$defs` entry the contract names.
    parts = {}
    for part in ("input", "output"):
        target = contract[part]["$ref"].rpartition("#/$defs/")[2]
        if target in schemas[ATD_SCHEMA]["$defs"]:
            parts[part] = atd_validator(target)
    for fixture in sorted((folder / "fixtures").glob("*.json")):
        recorded = json.loads(fixture.read_text(encoding="utf-8"))
        for error in validator.iter_errors(recorded):
            problems.append(f"fixtures/{fixture.name}: {error.message}")
        for part, part_validator in parts.items():
            if part not in recorded:
                continue
            for error in part_validator.iter_errors(recorded[part]):
                where = "/".join(str(step) for step in error.absolute_path) or "(root)"
                problems.append(f"fixtures/{fixture.name}: its {part} at {where}: {error.message}")
        for name in recorded.get("args", {}):
            if name not in contract.get("args", {}):
                problems.append(f"fixtures/{fixture.name}: its argument {name!r} is not one its contract declares")
    return problems


atd_checks = []
for refused_atd in sorted((atd / "refused").glob("*.atd")):
    if not refused_atd.with_name(refused_atd.stem + ".findings.json").is_file():
        atd_checks.append((refused_atd, [f"the refused description has no {refused_atd.stem}.findings.json"]))
for findings in sorted((atd / "refused").glob("*.findings.json")):
    if not findings.with_name(findings.name.removesuffix(".findings.json") + ".atd").is_file():
        atd_checks.append((findings, ["names no refused description beside it"]))
for trace in sorted([*atd.glob("*.trace.json"), *(repository / "definitions").rglob("*.trace.json")]):
    atd_checks.append((trace, check_trace(trace)))
for fixture in sorted([*atd.rglob("conformance.json"), *(repository / "definitions").rglob("conformance.json")]):
    atd_checks.append((fixture, check_conformance(fixture)))
for contract in sorted(atd.glob("capabilities/*/contract.json")):
    atd_checks.append((contract, check_capability(contract.parent)))
if "--atd-trees" in sys.argv:
    trees = Path(sys.argv[sys.argv.index("--atd-trees") + 1])
    tree_validator = atd_validator("Tree")
    tree_files = sorted(trees.rglob("*.tree.json"))
    if not tree_files:
        atd_checks.append((trees, ["holds no *.tree.json"]))
    for tree in tree_files:
        errors = sorted(tree_validator.iter_errors(json.loads(tree.read_text(encoding="utf-8"))), key=lambda e: list(e.absolute_path))
        atd_checks.append((tree, [f"at {'/'.join(str(p) for p in e.absolute_path) or '(root)'}: {e.message}" for e in errors[:10]]))
GROUPING_FIXTURE = DISL.partition("#")[0] + "#/$defs/GroupingFixture"


def check_grouping_fixture(path: Path) -> list[str]:
    """What a grouping fixture (DISL 0.9, section 12.4) must hold besides its schema: it names $defs/GroupingFixture,
    its groups are one per key, and together they hold the list's items, each once; a read's group holds items of the
    list only."""
    fixture = json.loads(path.read_text(encoding="utf-8"))
    problems = []
    if fixture.get("$schema") != GROUPING_FIXTURE:
        problems.append(f"names {fixture.get('$schema')!r}, not {GROUPING_FIXTURE}")
    items = fixture.get("list", [])
    if "groups" in fixture:
        keys, groups = fixture.get("keys", []), fixture["groups"]
        if len(keys) != len(groups):
            problems.append(f"it has {len(keys)} key(s) and {len(groups)} group(s)")
        grouped = sum(len(group) for group in groups)
        if grouped != len(items):
            problems.append(f"its groups hold {grouped} item(s), its list {len(items)}")
        for index, group in enumerate(groups):
            if not group:
                problems.append(f"its group {index} is empty, which no key's group is")
    for read in fixture.get("reads", []):
        for item in read["group"]:
            if item not in items:
                problems.append(f"the read of {read['key']!r} gives {item!r}, which is not in the list")
    return problems


grouping_fixtures = sorted((root / "disl" / "fixtures" / "grouping").glob("*.json"))
if not grouping_fixtures:
    atd_checks.append((root / "disl" / "fixtures" / "grouping", ["holds no grouping fixture"]))
for fixture in grouping_fixtures:
    atd_checks.append((fixture, check_grouping_fixture(fixture)))
for path, problems in atd_checks:
    name = path.relative_to(repository).as_posix() if repository in path.parents else path.as_posix()
    if problems:
        failures += 1
        print(f"FAIL {name}: {problems[0]}")
        for problem in problems[1:10]:
            print(f"  {problem}")
    else:
        print(f"ok   {name}: ATD checks")

# The former schema address (spec 104, SC-008): one example per language keeps it, to show it is still read, and each
# specification names it once; nothing else under specifications/, definitions/ or docs/ does.
FORMER_SCHEMA = re.compile(re.escape(FORMER_ADDRESS) + r"[a-z]+/schema/")
KEPT_AT_FORMER_ADDRESS = {
    "specifications/atd/mindmap.trace.json", "specifications/desl/minimal-table.des", "specifications/did/time-values.did",
    "specifications/disl/minimal-links.dis", "specifications/fbl/mindmap.fbl",
}
kept_found = set()
for folder in ("specifications", "definitions", "docs"):
    for path in sorted((repository / folder).rglob("*")):
        if not path.is_file():
            continue
        name = path.relative_to(repository).as_posix()
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        if not FORMER_SCHEMA.search(text):
            continue
        if name in KEPT_AT_FORMER_ADDRESS:
            kept_found.add(name)
        elif not re.fullmatch(r"specifications/[a-z]+/[A-Z]+-specification\.md", name):
            failures += 1
            print(f"FAIL {name}: names a schema at {FORMER_ADDRESS}; schemas are at {CURRENT_ADDRESS} (spec 104)")
for name in sorted(KEPT_AT_FORMER_ADDRESS - kept_found):
    failures += 1
    print(f"FAIL {name}: is kept to name a schema at {FORMER_ADDRESS}, and names none")

print(f"{len(examples)} example(s), {failures} invalid.")
sys.exit(1 if failures or not examples else 0)
