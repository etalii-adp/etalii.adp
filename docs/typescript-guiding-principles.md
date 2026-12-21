# TypeScript guiding principles

One set of rules for writing TypeScript in ADP, merged from six well-known guides. Every rule has a unique identifier of the form `ADP-<CATEGORY>-<NNN>`, where the middle part names its category, and uses one of three forms:

- **DO**: always follow it. Breaking it needs a written reason at the place where it is broken.
- **DON'T**: never do it, with the same exception.
- **CONSIDER**: follow it in most cases; deviate when you understand why it exists and the case is different.

Where the sources disagree, one choice was made and the rule says why; the choices are listed in [How conflicts were settled](#how-conflicts-were-settled). A repository's own written rules (its `CLAUDE.md`, lint configuration and `.editorconfig`) win over this page where they are stricter or more specific.

## Sources

| Tag | Source |
| --- | --- |
| G | [Google TypeScript Style Guide](https://google.github.io/styleguide/tsguide.html) |
| H | [TypeScript handbook, Do's and Don'ts](https://www.typescriptlang.org/docs/handbook/declaration-files/do-s-and-don-ts.html) |
| L | [typescript-eslint rules](https://typescript-eslint.io/rules/), mainly the `strict-type-checked` and `stylistic-type-checked` sets |
| D | [TypeScript Deep Dive style guide](https://basarat.gitbook.io/typescript/styleguide) |
| C | [TypeScript compiler team's coding guidelines](https://github.com/microsoft/TypeScript/wiki/Coding-guidelines) |
| E | *Effective TypeScript* by Dan Vanderkam, 2nd edition; `E12` is its item 12 |

## Categories

| Category | Covers |
| --- | --- |
| [CONFIG](#config-compiler-and-tooling) | Compiler options, lint and formatter |
| [NAMING](#naming-names-of-things) | Names of identifiers and files |
| [MODULE](#module-modules-imports-and-exports) | Files, imports and exports |
| [VAR](#var-variables-and-values) | Declaring variables and literals |
| [TYPE](#type-annotating-and-inferring-types) | Annotations, inference and the type syntax |
| [SAFETY](#safety-any-assertions-and-escape-hatches) | `any`, `unknown`, assertions and suppressions |
| [NULL](#null-absent-values) | `null`, `undefined` and optional values |
| [DESIGN](#design-designing-types) | Modelling a domain with types |
| [GENERIC](#generic-generics-and-type-level-code) | Type parameters and type-level programming |
| [FUNC](#func-functions) | Functions, parameters and overloads |
| [CLASS](#class-classes) | Classes, members and `this` |
| [ENUM](#enum-enumerations-and-other-non-ecmascript-features) | Enums, namespaces and other TypeScript-only runtime features |
| [FLOW](#flow-control-flow-and-operators) | Conditions, loops, `switch` and operators |
| [COLLECTION](#collection-objects-arrays-and-iteration) | Objects, arrays, maps and iteration |
| [ASYNC](#async-promises-and-async-code) | Promises and `async` |
| [ERROR](#error-errors-and-exceptions) | Throwing and catching |
| [SECURITY](#security-untrusted-input-and-dangerous-constructs) | Untrusted data and dangerous constructs |
| [API](#api-public-surface-and-declaration-files) | Exported surface and `.d.ts` files |
| [DOC](#doc-comments-and-documentation) | Comments and TSDoc |
| [FORMAT](#format-formatting) | Layout of the source text |
| [TEST](#test-testing-types-and-code) | Tests of code and of types |

## CONFIG: compiler and tooling

- **ADP-CONFIG-001** · **DO** turn on `strict` in every `tsconfig.json`, so `noImplicitAny`, `strictNullChecks` and the other strict checks all hold. *Why:* most of TypeScript's value is lost without them. *Sources:* E2, E83, G.
- **ADP-CONFIG-002** · **DO** also turn on `noUncheckedIndexedAccess`, `noImplicitOverride`, `noFallthroughCasesInSwitch` and `exactOptionalPropertyTypes` in new projects. *Why:* they close holes `strict` leaves open (indexing a missing key, a silent override, a forgotten `break`, `undefined` written into an optional property). *Sources:* E2, E48.
- **ADP-CONFIG-003** · **DO** turn on `verbatimModuleSyntax` and `erasableSyntaxOnly` in new projects. *Why:* they keep the emitted JavaScript a plain erasure of the source, which bundlers and Node's type stripping need; see ADP-ENUM-001. *Sources:* E3, E72.
- **ADP-CONFIG-004** · **DO** know which compiler options are in effect, including those inherited through `extends`, before reasoning about a type error. *Sources:* E2.
- **ADP-CONFIG-005** · **DO** run typescript-eslint with its type-checked rule sets (`strict-type-checked` and `stylistic-type-checked`) in every repository, and fail the build on an error. *Why:* many rules on this page are enforced by them and need type information. *Sources:* L.
- **ADP-CONFIG-006** · **DO** let one formatter, configured from the repository's `.editorconfig`, decide layout; see the FORMAT category. *Sources:* G, L.
- **ADP-CONFIG-007** · **DO** put `typescript` and every `@types/*` package in `devDependencies`, never in `dependencies`. *Sources:* E65.
- **ADP-CONFIG-008** · **DO** keep the versions of a library and of its `@types` package in step. *Sources:* E66.
- **ADP-CONFIG-009** · **CONSIDER** tracking type coverage (the share of identifiers whose type is `any`) and refusing a change that lowers it. *Sources:* E49.
- **ADP-CONFIG-010** · **CONSIDER** compiler performance when a build gets slow: split projects with project references, and avoid very large unions and deep recursive types. *Sources:* E78.

## NAMING: names of things

- **ADP-NAMING-001** · **DO** use `PascalCase` for classes, interfaces, type aliases, enums, enum members, type parameters and decorators. *Sources:* G, C, D.
- **ADP-NAMING-002** · **DO** use `camelCase` for variables, parameters, functions, methods, properties and module aliases. *Sources:* G, C, D.
- **ADP-NAMING-003** · **DO** use `CONSTANT_CASE` only for module-level constants whose value never changes and is meant as a fixed setting, and for static readonly class constants of that kind. A `const` that merely is not reassigned stays `camelCase`. *Sources:* G.
- **ADP-NAMING-004** · **DO** write acronyms and abbreviations as one word: `loadHttpUrl`, `XmlParser`, not `loadHTTPURL`. *Sources:* G.
- **ADP-NAMING-005** · **DO** use whole, descriptive words in names, and the words of the problem domain. **DON'T** shorten words by dropping letters, except for abbreviations everyone in the domain knows. *Sources:* G, C, E41.
- **ADP-NAMING-006** · **DON'T** prefix interfaces with `I` or suffix types with `Type`, `Interface` or similar. *Why:* the standard library does not (`Window`, `Document`), and the name should say what a thing is, not how it is declared. *Sources:* G, C, D.
- **ADP-NAMING-007** · **DON'T** use `_` as a prefix or suffix of any identifier, private members included; the `private` keyword says it. A parameter that must exist but is unused is the one exception, where the lint configuration allows it. *Sources:* G, C.
- **ADP-NAMING-008** · **DON'T** put type information in a name (Hungarian notation: `strName`, `aItems`), and don't end an observable with `$` unless the repository already does so throughout. *Sources:* G.
- **ADP-NAMING-009** · **DO** name a boolean so that it reads as a statement: `isVisible`, `hasChildren`, `canUndo`. *Sources:* G.
- **ADP-NAMING-010** · **DO** name a type parameter with one capital letter (`T`, `K`, `V`) when its role is obvious, and `PascalCase` with a `T` prefix or a full word (`TItem`, `Item`) when there are several or the role is not obvious. *Sources:* G, E50.
- **ADP-NAMING-011** · **DO** name files in lower case, with one style across a repository. **CONSIDER** `kebab-case.ts` for a new repository. *Sources:* G, D.
- **ADP-NAMING-012** · **DON'T** hand-edit a file whose name contains `.generated.`; change its generator. *Sources:* C.

## MODULE: modules, imports and exports

- **ADP-MODULE-001** · **DO** write ES modules (`import` and `export`). **DON'T** use `require()`, `module.exports`, `namespace` for code organisation, or `/// <reference path>` in source. *Sources:* G, L, E72.
- **ADP-MODULE-002** · **DO** use named exports. **DON'T** use `export default`. *Why:* a named export has one name everywhere, so renames, search and auto-import work. *Sources:* G.
- **ADP-MODULE-003** · **DO** import types with `import type` (or the inline `type` modifier), and **DON'T** let a type-only import cause a side effect. *Sources:* G, L, E.
- **ADP-MODULE-004** · **DON'T** export mutable bindings (`export let`). Export a function that returns or changes the value instead. *Sources:* G.
- **ADP-MODULE-005** · **DO** export only what other modules use; keep everything else module-private. *Sources:* G, C.
- **ADP-MODULE-006** · **DON'T** write classes that only hold static members to group functions; export the functions from the module. *Sources:* G, L.
- **ADP-MODULE-007** · **DON'T** add values or types to the global scope, and **DON'T** change built-in prototypes. When the environment really adds a global, declare it in one `declare global` block. *Sources:* G, C, E47.
- **ADP-MODULE-008** · **DO** keep a file about one logical part; split it when it holds two. *Sources:* C, G.
- **ADP-MODULE-009** · **DON'T** create import cycles between modules. *Sources:* G.
- **ADP-MODULE-010** · **CONSIDER** relative imports within one package and package names across packages, without deep imports into another package's internals. *Sources:* G.

## VAR: variables and values

- **ADP-VAR-001** · **DO** declare with `const`, and with `let` only when the variable is reassigned. **DON'T** use `var`. *Sources:* G, L, E79.
- **ADP-VAR-002** · **DO** declare one variable per statement. *Sources:* G, C.
- **ADP-VAR-003** · **DO** use one variable for one type; declare a new variable rather than reuse one for a value of another type. *Sources:* E19.
- **ADP-VAR-004** · **DO** build an object all at once, with a literal or spread, rather than add properties one by one. *Why:* the type is then right from the start. *Sources:* E21.
- **ADP-VAR-005** · **DO** use literals: `[]`, `{}`, `''`. **DON'T** call `new Array(n)`, `new Object()`, or the wrapper constructors `new String()`, `new Number()`, `new Boolean()`. *Sources:* G, E10.
- **ADP-VAR-006** · **DO** use `as const` for a literal whose exact values matter, rather than writing the literal types out by hand. *Sources:* L, E20.
- **ADP-VAR-007** · **DO** convert with `Number(x)`, `String(x)` and `Boolean(x)` (or `!!x`), and check the result of `Number` for `NaN`. **DON'T** use unary `+` or `parseInt` without a radix. *Sources:* G.
- **ADP-VAR-008** · **DO** use template literals to build strings from parts; **DON'T** put a value without a useful string form (an object, `null`, `undefined`) in one. *Sources:* G, L.

## TYPE: annotating and inferring types

- **ADP-TYPE-001** · **DON'T** annotate a type the compiler infers correctly, such as a local initialised with a literal or a call. *Sources:* E18, L, G.
- **ADP-TYPE-002** · **DO** annotate the parameters of every function, and the return type of every exported function and method. *Why:* it keeps the public contract stable and puts errors where they are made. *Sources:* E18, L, G.
- **ADP-TYPE-003** · **DO** annotate an object literal's declaration (`const x: Point = {...}`) rather than assert it (`{...} as Point`). *Why:* annotation checks excess and missing properties; assertion does not. *Sources:* E9, E11, G.
- **ADP-TYPE-004** · **CONSIDER** typing a whole function expression with a function type (`const f: Handler = (e) => ...`) when several functions share one signature. *Sources:* E12.
- **ADP-TYPE-005** · **DO** use `interface` for the shape of an object, and `type` for unions, intersections, tuples, function types, mapped and conditional types. *Sources:* G, L, D, E13.
- **ADP-TYPE-006** · **DO** write `T[]` and `readonly T[]` for an array of a simple type, and `Array<T>` / `ReadonlyArray<T>` when `T` is a union, function or other compound type. *Sources:* G, L, D.
- **ADP-TYPE-007** · **DO** use `Record<K, V>` rather than an index signature (`{ [key: string]: V }`) when you need a dictionary type. *Sources:* L.
- **ADP-TYPE-008** · **DO** use the primitive types `string`, `number`, `boolean`, `symbol`, `bigint`. **DON'T** use `String`, `Number`, `Boolean`, `Symbol`, `Object`, `Function` or `{}` as types. *Why:* the capitalised ones are wrapper objects, and `{}` and `Object` allow almost anything. *Sources:* H, G, L, E10.
- **ADP-TYPE-009** · **DO** use `object` for "any non-primitive", `unknown` for "any value", and a function type for "a function". *Sources:* H, L.
- **ADP-TYPE-010** · **DO** use `readonly` for properties, arrays and tuples that the code does not change, and `Readonly<T>` for parameters it must not change. *Sources:* E14, G, L.
- **ADP-TYPE-011** · **DO** treat objects and arrays received from another component as immutable. *Sources:* C, E14.
- **ADP-TYPE-012** · **DO** derive types from other types and values (`keyof`, `typeof`, indexed access, `Pick`, `Omit`, mapped types) rather than repeat them. *Sources:* E15, E61.
- **ADP-TYPE-013** · **DON'T** write a type so elaborate that a reader cannot follow it; when derivation gets hard to read, write the type out or generate it. *Sources:* G, E58.
- **ADP-TYPE-014** · **DO** let narrowing work: check with `typeof`, `instanceof`, `in`, a discriminant or a type guard, and keep the narrowed value in one variable rather than re-reading a property. *Sources:* E22, E23.
- **ADP-TYPE-015** · **DO** write a user-defined type guard (`x is T`) or assertion function (`asserts x is T`) when a check is repeated, and make it check what it claims. *Sources:* E22, G.
- **ADP-TYPE-016** · **DO** use `satisfies` when a value must conform to a type and keep its narrower inferred type. *Sources:* E.
- **ADP-TYPE-017** · **DON'T** use the angle-bracket assertion `<T>x`; use `x as T` where an assertion is allowed (ADP-SAFETY-004). *Sources:* G, L.

## SAFETY: `any`, assertions and escape hatches

- **ADP-SAFETY-001** · **DON'T** use `any`. *Why:* it switches off checking for the value and for everything it touches. *Sources:* G, L, E5.
- **ADP-SAFETY-002** · **DO** use `unknown` for a value whose type is not known, and narrow it before use. *Sources:* G, L, E46.
- **ADP-SAFETY-003** · **DO**, when `any` cannot be avoided (a library's types are wrong), keep it as narrow as possible: in one expression, as a precise form (`any[]`, `Record<string, any>`, `(...args: any[]) => unknown`), never on a function's parameter or return type, and with a comment saying why. *Sources:* E43, E44, G.
- **ADP-SAFETY-004** · **CONSIDER** a type assertion (`as T`) wrong unless you know more than the compiler can, and say what you know in a comment. **DON'T** use a double assertion (`as unknown as T`) outside a function that hides it (ADP-SAFETY-005). *Sources:* E9, G, D, L.
- **ADP-SAFETY-005** · **DO** put an unsafe assertion that cannot be avoided inside a small function with a correct signature, so callers stay type-safe. *Sources:* E45.
- **ADP-SAFETY-006** · **DON'T** use the non-null assertion `!`. Check, narrow or throw instead. *Sources:* L, G.
- **ADP-SAFETY-007** · **DON'T** write an assertion the compiler does not need. *Sources:* L.
- **ADP-SAFETY-008** · **DON'T** use `@ts-ignore` or `@ts-nocheck`. **DO**, if a line truly must be excused, use `@ts-expect-error` with a description of why. *Why:* `@ts-expect-error` fails once the error is gone. *Sources:* G, L.
- **ADP-SAFETY-009** · **DON'T** pass, return, call, index or assign a value typed `any` (lint's `no-unsafe-*` rules). *Sources:* L.
- **ADP-SAFETY-010** · **DO** know the soundness traps (indexing arrays and records, unchecked function parameter bivariance, mutation through an alias, object spread over optional properties) and guard against them where values cross a boundary. *Sources:* E48.
- **ADP-SAFETY-011** · **DO** replace monkey patching (adding properties to `window`, the DOM or a built-in) with a typed alternative: a map, a wrapper, or an augmentation declared once. *Sources:* E47, G.

## NULL: absent values

- **ADP-NULL-001** · **DO** use `undefined` for an absent value, including in optional properties and parameters. *Sources:* C, D.
- **ADP-NULL-002** · **DO** use `null` only where an outside API or format requires it (JSON, the DOM, a library), and convert at that boundary. *Sources:* D, G.
- **ADP-NULL-003** · **DO** use an optional property (`name?: string`) or parameter rather than adding `| undefined` to its type, unless "present but `undefined`" must be told apart from "absent". *Sources:* G, E37.
- **ADP-NULL-004** · **CONSIDER** every optional property a cost: each one doubles the states to handle. Prefer required properties, and a separate type for the shape that lacks them. *Sources:* E37.
- **ADP-NULL-005** · **DON'T** put `null` or `undefined` in a type alias (`type MaybeUser = User | undefined`); add it where the alias is used. *Sources:* G, E32.
- **ADP-NULL-006** · **DO** push absent values to the edge of a type: make an object either entirely present or entirely absent, not a set of independently nullable fields. *Sources:* E33.
- **ADP-NULL-007** · **DO** use a distinct type for a special value (`undefined` or a tagged object) rather than an in-domain sentinel such as `-1` or `''`. *Sources:* E36.
- **ADP-NULL-008** · **DO** use `??` for defaults and `?.` for optional access. **DON'T** use `||` for a default when `0`, `''` or `false` are valid values. *Sources:* L.
- **ADP-NULL-009** · **DO** compare with `=== undefined` (or `== null` when both `null` and `undefined` must match, the one place `==` is allowed; see ADP-FLOW-001). *Sources:* G, D.

## DESIGN: designing types

- **ADP-DESIGN-001** · **DO** design types that can only represent valid states. *Sources:* E29.
- **ADP-DESIGN-002** · **DO** model alternatives as a discriminated union of interfaces (a shared `kind` property) rather than one interface whose properties are unions. *Sources:* E34, G.
- **ADP-DESIGN-003** · **DO** use string literal unions and template literal types rather than `string` when the set of values is known. *Sources:* E35, E54.
- **ADP-DESIGN-004** · **CONSIDER** a branded type (`string & { readonly __brand: 'UserId' }`) for values of one primitive type that must not be mixed up. *Sources:* E64.
- **ADP-DESIGN-005** · **DO** model "exactly one of" with a union, and when properties exclude each other use optional `never` properties. *Sources:* E63.
- **ADP-DESIGN-006** · **DON'T** give a function several adjacent parameters of the same type; take an object with named properties. *Sources:* E38.
- **ADP-DESIGN-007** · **DO** be liberal in what you accept and strict in what you return: accept broad parameter types, return precise ones. *Sources:* E30.
- **ADP-DESIGN-008** · **DO** prefer an imprecise type to an inaccurate one; when a precise type cannot be correct, use a broader one. *Sources:* E40.
- **ADP-DESIGN-009** · **DO** unify similar types into one rather than model small differences, unless the differences carry meaning. *Sources:* E39.
- **ADP-DESIGN-010** · **DON'T** derive a type from a few example values; derive it from a specification, a schema or generated code. *Sources:* E42.
- **ADP-DESIGN-011** · **DO** use `Record<Key, V>` with a key union to keep values in step with a set of keys, so a new key cannot be forgotten. *Sources:* E61.
- **ADP-DESIGN-012** · **CONSIDER** a bit flag or a union when a type would have more than two related boolean properties. *Sources:* C.

## GENERIC: generics and type-level code

- **ADP-GENERIC-001** · **DO** think of a generic type as a function between types, with constraints (`extends`) as its parameter types. *Sources:* E50.
- **ADP-GENERIC-002** · **DON'T** declare a type parameter that appears only once; a type parameter must relate two or more types. *Sources:* E51, L, H.
- **ADP-GENERIC-003** · **DON'T** declare a type parameter that is not used. *Sources:* H, L.
- **ADP-GENERIC-004** · **CONSIDER** a conditional type instead of overloads when the return type depends on the argument type. *Sources:* E52.
- **ADP-GENERIC-005** · **DO** know when a conditional type distributes over a union, and wrap both sides in `[...]` to stop it. *Sources:* E53.
- **ADP-GENERIC-006** · **DO** write recursive generic types tail-recursively. *Sources:* E57.
- **ADP-GENERIC-007** · **DO** check how a type displays in the editor and keep it readable. *Sources:* E56.
- **ADP-GENERIC-008** · **CONSIDER** code generation instead of a complex type-level program. *Sources:* E58.
- **ADP-GENERIC-009** · **CONSIDER** a class or currying to give type inference a new place to infer a type parameter when a caller must set some and infer others. *Sources:* E28.

## FUNC: functions

- **ADP-FUNC-001** · **DO** declare a named top-level function with `function name()`. *Sources:* G.
- **ADP-FUNC-002** · **DO** use an arrow function for a callback or nested function, rather than a `function` expression. *Sources:* G, C.
- **ADP-FUNC-003** · **DON'T** use `this` in a function that is not a method; use an arrow function to keep `this` of the enclosing method, and **DON'T** alias `this` (`const self = this`). *Sources:* G, L.
- **ADP-FUNC-004** · **DO** give an arrow function a block body when its value is not used, so it returns nothing. *Sources:* G, L.
- **ADP-FUNC-005** · **DO** use default parameters and rest parameters rather than `arguments`. *Sources:* G.
- **ADP-FUNC-006** · **DO** use rest parameters with tuple types to type functions whose parameters vary. *Sources:* E62.
- **ADP-FUNC-007** · **DON'T** write overloads that differ only in trailing parameters; use optional parameters. *Sources:* H.
- **ADP-FUNC-008** · **DON'T** write overloads that differ only in the type of one parameter; use a union type. *Sources:* H, L.
- **ADP-FUNC-009** · **DO** order overloads from the most specific to the most general, and keep them next to each other. *Sources:* H, L.
- **ADP-FUNC-010** · **DO** type a callback whose return value is ignored as returning `void`, not `any`. *Sources:* H.
- **ADP-FUNC-011** · **DON'T** make a callback's parameters optional unless the caller really may omit them; a callback may ignore parameters anyway. *Sources:* H.
- **ADP-FUNC-012** · **DON'T** write overloads that differ only in the number of callback parameters. *Sources:* H.
- **ADP-FUNC-013** · **DO** provide a type for `this` in a callback when it is part of the callback's API. *Sources:* E69.
- **ADP-FUNC-014** · **DO** use `void` only as a return type or a type argument, never as a parameter or property type. *Sources:* L.
- **ADP-FUNC-015** · **DON'T** use a value of type `void` in an expression, and **DON'T** pass a function returning a promise where `void` is expected (ADP-ASYNC-003). *Sources:* L.
- **ADP-FUNC-016** · **DON'T** leave an empty function body without a comment saying why it is empty. *Sources:* L.

## CLASS: classes

- **ADP-CLASS-001** · **CONSIDER** plain functions and data before a class; use a class when it holds state together with the behaviour that keeps that state consistent. *Sources:* C, G, L.
- **ADP-CLASS-002** · **DO** mark members `private` or `protected` as narrowly as possible, and `readonly` when never reassigned after construction. *Sources:* G, L.
- **ADP-CLASS-003** · **DON'T** write `public`; members are public by default. *Sources:* G.
- **ADP-CLASS-004** · **DO** use TypeScript's `private` for members. **CONSIDER** an ECMAScript `#private` field only where privacy must hold at run time, and keep to one of the two within a class. *Sources:* G, E72.
- **ADP-CLASS-005** · **DON'T** use parameter properties (`constructor(private readonly x: X)`); declare the field and assign it. *Why:* they are not ECMAScript and `erasableSyntaxOnly` refuses them (ADP-CONFIG-003). *Sources:* E72, L.
- **ADP-CLASS-006** · **DON'T** write a constructor that does nothing but call `super` with the same arguments. *Sources:* G, L.
- **ADP-CLASS-007** · **DO** mark a method that overrides one of its base class with `override`. *Sources:* E, G.
- **ADP-CLASS-008** · **DO** keep getters free of side effects and cheap. **DON'T** write a setter that does more than validate and store; use a method that says what it does. *Sources:* G, D.
- **ADP-CLASS-009** · **DON'T** write a getter without a reason when a `readonly` property does the job. *Sources:* G, L.
- **ADP-CLASS-010** · **DO** call a constructor with parentheses, even without arguments: `new Foo()`. *Sources:* G.
- **ADP-CLASS-011** · **DON'T** use decorators unless a framework the repository already uses requires them. *Sources:* G, E72.
- **ADP-CLASS-012** · **CONSIDER** returning `this` from a fluent method with the `this` type so subclasses chain correctly. *Sources:* L.

## ENUM: enumerations and other non-ECMAScript features

- **ADP-ENUM-001** · **DO** prefer ECMAScript features to TypeScript-only runtime features. **DON'T** write `enum`, `const enum`, `namespace` or parameter properties in new code. *Why:* they emit code that plain type stripping cannot produce, and `erasableSyntaxOnly` refuses them. *Sources:* E72, G, L.
- **ADP-ENUM-002** · **DO** model a fixed set of values as a union of string literals, and when the values are also needed at run time, as an `as const` object with a type derived from it. *Sources:* E35, E72, L.
- **ADP-ENUM-003** · **DO**, in existing code that keeps an `enum`, give every member an explicit literal value, use string values, never mix string and number members, and never repeat a value. *Sources:* L, G.
- **ADP-ENUM-004** · **DON'T** use an enum value as a boolean or compare it to a literal of another type. *Sources:* G, L.

## FLOW: control flow and operators

- **ADP-FLOW-001** · **DO** compare with `===` and `!==`. The one exception is `x == null`, which matches both `null` and `undefined` (ADP-NULL-009). *Sources:* G, D.
- **ADP-FLOW-002** · **DO** put the body of every `if`, `else`, `for`, `while` and `do` in braces. *Sources:* G, C.
- **ADP-FLOW-003** · **DO** make every `switch` on a union exhaustive: handle every member and end with a `default` that passes the value to a function taking `never`. *Sources:* E59, L, G.
- **ADP-FLOW-004** · **DON'T** let a `case` with statements fall through to the next. *Sources:* G.
- **ADP-FLOW-005** · **DON'T** write a condition that is always true or always false according to its types. *Sources:* L.
- **ADP-FLOW-006** · **DON'T** use the comma operator, labelled statements outside nested loops, `with` or `debugger`. *Sources:* G.
- **ADP-FLOW-007** · **DON'T** put an assignment inside a condition. *Sources:* G.
- **ADP-FLOW-008** · **CONSIDER** an early return to keep the main path unindented. *Sources:* G.

## COLLECTION: objects, arrays and iteration

- **ADP-COLLECTION-001** · **DON'T** use `for...in`. **DO** iterate an object with `for...of` over `Object.entries()`, `Object.keys()` or `Object.values()`, knowing those give `string` keys (ADP-COLLECTION-002). *Sources:* C, G, E60.
- **ADP-COLLECTION-002** · **DO** know that an object of type `T` may have more keys than `T` names, and type the result of `Object.keys` accordingly instead of asserting `keyof T`. *Sources:* E60, E4.
- **ADP-COLLECTION-003** · **DO** use `for...of` to iterate an array for side effects, and `map`, `filter`, `find`, `some`, `every` and `reduce` to compute a value. *Sources:* G, C, E26, L.
- **ADP-COLLECTION-004** · **DO** use a `Map` or `Set` for keyed data that changes at run time, rather than an object used as a dictionary. **DON'T** `delete` a computed key of an object. *Sources:* G, L, E16.
- **ADP-COLLECTION-005** · **CONSIDER** a more precise type than an index signature: a `Map`, a `Record` over a key union, or an interface. **DON'T** use a numeric index signature; use an array, tuple or `ArrayLike`. *Sources:* E16, E17.
- **ADP-COLLECTION-006** · **DO** use spread (`[...a]`, `{...o}`) to copy, and `Array.from` to convert an iterable. **DON'T** spread a value that is not iterable or an object. *Sources:* G.
- **ADP-COLLECTION-007** · **DO** use `includes`, `startsWith`, `endsWith` and `at` rather than index arithmetic or `indexOf` comparisons. *Sources:* L.
- **ADP-COLLECTION-008** · **DO** give `reduce` its result type as a type argument, not by asserting the initial value. *Sources:* L.
- **ADP-COLLECTION-009** · **DO** destructure objects and arrays where it makes code clearer, with defaults on the left of the `=`. *Sources:* G.

## ASYNC: promises and async code

- **ADP-ASYNC-001** · **DO** use `async` and `await` rather than callbacks or `.then` chains. *Sources:* E27, G.
- **ADP-ASYNC-002** · **DON'T** leave a promise floating: await it, return it, or handle its rejection. Mark a deliberate fire-and-forget with `void` and a comment. *Sources:* L.
- **ADP-ASYNC-003** · **DON'T** pass an async function where a function returning `void` is expected (an event handler, `forEach`), and **DON'T** use a promise as a condition. *Sources:* L.
- **ADP-ASYNC-004** · **DON'T** `await` a value that is not a promise, and **DON'T** mark a function `async` that does not `await`. *Sources:* L.
- **ADP-ASYNC-005** · **DO** `return await` inside `try`, so a rejection is caught there; elsewhere return the promise. *Sources:* L.
- **ADP-ASYNC-006** · **DO** run independent operations together with `Promise.all` (or `allSettled`) rather than awaiting them one by one. *Sources:* E27.
- **ADP-ASYNC-007** · **DON'T** mix callbacks and promises for one operation; a function is either asynchronous or not, always. *Sources:* E27.

## ERROR: errors and exceptions

- **ADP-ERROR-001** · **DO** throw only `Error` objects or instances of subclasses of `Error`, created with `new`. *Sources:* G, L.
- **ADP-ERROR-002** · **DO** reject promises only with `Error` objects. *Sources:* L.
- **ADP-ERROR-003** · **DO** treat a caught value as `unknown` and narrow it before use (`useUnknownInCatchVariables`, which `strict` turns on). *Sources:* G, L.
- **ADP-ERROR-004** · **DON'T** catch an error to ignore it. An empty `catch` holds a comment saying why ignoring is right. *Sources:* G.
- **ADP-ERROR-005** · **DO** keep the original error as `cause` when wrapping it in another. *Sources:* G.
- **ADP-ERROR-006** · **CONSIDER** returning a result type (a discriminated union of success and failure) for an expected failure, and throwing only for an unexpected one. *Sources:* E29, G.
- **ADP-ERROR-007** · **DO** write error messages that are full sentences in the present tense, ending with a period, naming the specific thing that is wrong. *Sources:* C.

## SECURITY: untrusted input and dangerous constructs

- **ADP-SECURITY-001** · **DO** validate data that enters from outside the program (network, files, user input, `JSON.parse`, `postMessage`, storage) at run time before trusting its type. Types are erased and prove nothing about outside data. *Sources:* E74, E3.
- **ADP-SECURITY-002** · **CONSIDER** one schema as the source of both the run-time check and the static type (a schema library or a generator), so the two cannot drift. *Sources:* E74, E58.
- **ADP-SECURITY-003** · **DON'T** use `eval`, `new Function(...)`, or a string argument to `setTimeout` or `setInterval`. *Sources:* G.
- **ADP-SECURITY-004** · **DON'T** assign untrusted text to `innerHTML`, `outerHTML` or `document.write`; use `textContent` or a sanitiser. *Sources:* G.
- **ADP-SECURITY-005** · **DON'T** put a secret (key, token, password) in source, a test fixture or a log. *Sources:* G.
- **ADP-SECURITY-006** · **DON'T** convert an untrusted value to string implicitly (an object becomes `[object Object]`); check its type first. *Sources:* L.
- **ADP-SECURITY-007** · **DO** model the environment accurately (browser or Node, the DOM version, global variables) so the compiler checks what really exists. *Sources:* E76, E75.

## API: public surface and declaration files

- **ADP-API-001** · **DO** export every type that appears in an exported function's or class's signature. *Sources:* E67.
- **ADP-API-002** · **DO** keep the types of a published API stable: a change to an exported type is a change to the API. *Sources:* E66, G.
- **ADP-API-003** · **DO** use module augmentation (`declare module`) to correct or extend a library's types, rather than asserting at each call. *Sources:* E71.
- **ADP-API-004** · **CONSIDER** mirroring the few types you need from a dependency instead of depending on all of it, to keep consumers free of it. *Sources:* E70.
- **ADP-API-005** · **DO**, in a `.d.ts` file, follow the FUNC rules on overloads and callbacks (ADP-FUNC-007 to ADP-FUNC-012), and **DON'T** declare a type parameter that is not used (ADP-GENERIC-003). *Sources:* H.
- **ADP-API-006** · **DO** declare a method of an interface as a property with a function type (`compare: (a: T, b: T) => number`), not as a method signature, so its parameters are checked strictly. *Sources:* L, E48.

## DOC: comments and documentation

- **ADP-DOC-001** · **DO** document every exported function, class, interface and type with a TSDoc comment (`/** ... */`). *Sources:* G, C, E68.
- **ADP-DOC-002** · **DON'T** repeat type information in a comment (no `{string}` in `@param`); the signature says it. *Sources:* G, E31.
- **ADP-DOC-003** · **DO** write comments that say why, not what the code plainly does. *Sources:* G.
- **ADP-DOC-004** · **DO** use `//` for implementation comments and `/** */` only for documentation. *Sources:* G.
- **ADP-DOC-005** · **DON'T** leave commented-out code. *Sources:* G.
- **ADP-DOC-006** · **DO** keep units and invariants in names or types (`timeoutMs`, a branded type) rather than only in a comment. *Sources:* E31, E64.

## FORMAT: formatting

The formatter applies these; they are stated so code written by hand matches it.

- **ADP-FORMAT-001** · **DO** indent with 2 spaces, never tabs. *Sources:* G, D.
- **ADP-FORMAT-002** · **DO** use double quotes for strings, and template literals instead of escaping or concatenation. *Why:* ADP's `.editorconfig` sets double quotes. *Sources:* C.
- **ADP-FORMAT-003** · **DO** end every statement with a semicolon. *Sources:* G, D, C.
- **ADP-FORMAT-004** · **DO** put an opening brace on the line of the statement that opens it. *Sources:* G, C.
- **ADP-FORMAT-005** · **DO** use trailing commas in multi-line literals, parameter lists and imports. *Sources:* G.
- **ADP-FORMAT-006** · **DO** keep the arrangement of arrow function parameter parentheses to the formatter; don't change it by hand. *Sources:* C, G.
- **ADP-FORMAT-007** · **DO** use `CRLF` or `LF` line endings as the repository's `.editorconfig` and `.gitattributes` say. *Sources:* repository rules.

## TEST: testing types and code

- **ADP-TEST-001** · **DO** write tests for complex types: assert the types they produce, including what they must refuse (`@ts-expect-error` in a type test). *Sources:* E55.
- **ADP-TEST-002** · **DO** understand that type checking and unit tests catch different mistakes; neither replaces the other. *Sources:* E77.
- **ADP-TEST-003** · **DON'T** use `any` or assertions in tests to get past the types; build correctly typed test data with a helper. *Sources:* L, E45.
- **ADP-TEST-004** · **DO** debug the TypeScript source through source maps, not the emitted JavaScript. *Sources:* E73.
- **ADP-TEST-005** · **DO** migrate JavaScript to TypeScript module by module up the dependency graph, and don't call it done until `noImplicitAny` passes. *Sources:* E80, E81, E82, E83.

## How conflicts were settled

| Topic | The sources | Choice |
| --- | --- | --- |
| `null` or `undefined` | C: never `null`. D: `undefined`, `null` for APIs. G: both, prefer optional | `undefined`; `null` only at a boundary that needs it (ADP-NULL-001, 002) |
| Enums | D, C: PascalCase enum members. G: enums allowed, CONSTANT_CASE members. E: prefer ECMAScript features | No new enums; literal unions and `as const` objects; PascalCase members in existing enums (ADP-ENUM-001 to 003, ADP-NAMING-001) |
| Parameter properties | G: allowed. E, L: avoid | Not used, because `erasableSyntaxOnly` refuses them (ADP-CLASS-005) |
| `private` or `#private` | G: no `#private`. E: prefer ECMAScript features | `private` by default, `#private` where run-time privacy matters (ADP-CLASS-004) |
| Classes | C: no classes in its pipeline (codebase-specific). G, L: classes allowed | Plain functions first, classes for state with behaviour (ADP-CLASS-001) |
| Return type annotations | G: optional. E: avoid inferable types. L: explicit module boundary types | Annotate exported functions; infer locals (ADP-TYPE-001, 002) |
| `T[]` or `Array<T>` | G: `T[]` for simple, `Array<T>` for complex. D: `T[]` | G's rule (ADP-TYPE-006) |
| `interface` or `type` | G: interface for objects. D: type for unions, interface for `extends`. L: interface | Interface for object shapes, type for everything else (ADP-TYPE-005) |
| Loops | C: library `forEach`, `map`. G: `for...of` preferred. E: functional constructs | `for...of` for side effects, array methods to compute (ADP-COLLECTION-003) |
| Quotes | G, D: single. C: double | Double, as ADP's `.editorconfig` sets (ADP-FORMAT-002) |
| Indentation | C: 4 spaces. G, D: 2 | 2, as ADP's `.editorconfig` sets (ADP-FORMAT-001) |
| Arrow parameter parentheses | C: only when needed. G: formatter | The formatter (ADP-FORMAT-006) |
| File names | D: camelCase. G: lower case | Lower case, one style per repository, kebab-case for new ones (ADP-NAMING-011) |
| `switch` default | G: always a `default`. L, E: exhaustiveness on unions | Both: a `default` that asserts `never` (ADP-FLOW-003) |
