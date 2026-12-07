# Contract: what the `grammar` family needs from EtAlii.Lark for the JVM

This is the interface the `fbl` module depends on, not the port's design. The port follows EtAlii.Lark's other three implementations (Rust `etalii-lark`, TypeScript `@etalii/lark`, .NET `EtAlii.Lark`) and gives the same verdicts on the same grammars.

## Needed

| Need | Why (FBL) |
| --- | --- |
| Build a grammar from Lark notation text, as ATD grammar notation writes it (rules, terminals, `%import`, `%ignore`, `?` and `_` rules, priorities), in strict LALR(1) mode | 4.9: the binding carries the grammar inline or in a `.lark` file beside it |
| Refuse a grammar with an LALR(1) conflict, naming the conflict (state, symbols, rules) | 14.1: such a binding is refused when it loads |
| Parse a body into a tree whose every node and token has its byte range (start, end) in the body as UTF-8 | 4.9, 6.3: a node's splice is its byte range |
| Keep a node's rule name and a token's terminal name | 4.9: rules select nodes by name |
| Error recovery: report where a parse fails, and let the caller resume at a token the caller names (statement and block boundaries) | 4.9, 7.4: `recover`, `nested`, `unclosed` |
| Comments and ignored tokens available with their ranges | 4.9 (0.11): a comment is owned by the statement it stands on or before |
| No network, no native code, Java at the plug-in's language level, Apache-2.0 | IntelliJ principles: platform constraints |

## Not needed

Earley parsing, the standalone tree builder's transformers, and grammar-to-code generation.

## Delivery

- Released from vrenken/EtAlii.Lark, beside the other three, under a version the `fbl` module pins in `fbl/build.gradle.kts`.
- The repository it is published to, Maven Central or GitHub Packages, is decided in that repository.
- Its pull requests are Peter's to review and merge.
