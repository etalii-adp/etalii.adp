# Contract: the ratchet of corpus tests that do not pass yet

## File

`fbl/testdata/pending.json`:

```json
{
  "ConformanceFixturesTest#theFixturePasses(conformance/fixtures/structurizr-add-view)": { "construct": "grammar", "fbl": "0.9", "section": "4.9" },
  "ConformanceFixturesTest#theFixturePasses(conformance/fixtures/yaml-stream-read)":     { "construct": "stream",  "fbl": "0.22", "section": "4.3" }
}
```

- Keys are JUnit's ids of the test invocations, `<TestClass>#<method>(<arguments>)`, as built in etalii.adp.ide.intellij PR 43 (the `binding:`/`fixture:` ids of [data-model.md](../data-model.md) were the plan).
- Every entry names the construct, its FBL version and its section. The construct is FBL's own name for it.
- Keys are sorted, so a diff shows what changed.

## Test

`PendingRatchetTest` runs every corpus and definitions test and compares the results with the file:

| Test result | In `pending.json` | Outcome |
| --- | --- | --- |
| passes | no | pass |
| fails | yes | pass. The failure is reported as expected, with the construct |
| passes | yes | **fail**: "<id> passes now; remove its line from pending.json" |
| fails | no | **fail**: the test's own failure |
| (no such test) | yes | **fail**: "<id> is no corpus test" |

`ConformanceFixturesTest` and `DefinitionBindingsTest` skip what is pending, so that the ratchet is the single place where a pending test is judged.

## Rules

- The first delivery writes the file from the first run: every test that fails then.
- A later pull request only removes lines, except one that copies a newer corpus. That one may add lines for tests the newer corpus brings.
- The feature is done when the file is `{}` (SC-001).
