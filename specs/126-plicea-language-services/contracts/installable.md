# Contract: what a tool lets a person download and install

General, in `ide-language` for the language tools; the Settings dialog knows only the two additions to `ToolFetchable`.

```ts
interface Installable {
  name: string; publisher: string; version: string; licence: string;
  setting: string;
  systems: Record<`${'win32' | 'darwin' | 'linux'}-${'x64' | 'arm64'}`, {
    address: string;          // https, of a host the tool declares
    bytes: number;
    sha256?: string;          // absent only where the publisher gives none; the button says so
    unpack: 'zip' | 'tar.gz' | 'tgz' | 'gz' | 'nupkg';
    program: string;          // its path inside what was unpacked
  }>;
}
```

- `languageFound` answers what the setting comes to (the program's path and version) and, where nothing is found and the system has an entry, throws a `ToolFetchable` whose label is `Download and install` and whose message names the program, publisher, version, licence and size.
- `ToolFetchable.fetch.run(told)` is handed `told: { progress(done, of), signal }`; the Settings dialog shows the progress and a Cancel that ends the signal.
- The download goes to `<programs>/.<name>-<version>.part`, is checked against `sha256`, unpacked into `<programs>/.<name>-<version>.new` and renamed to `<programs>/<name>-<version>` last. Any failure removes the two temporary names and is refused with a sentence, which the dialog reports in the Problems.
- Unpacking refuses an entry whose path leaves the folder, and links.
- A setting whose value is a path under `<programs>` has a `Remove` beside it, which deletes the folder and clears the setting.
- Nothing starts a download but the press: no call, no agent function and no guest reaches `run`.
- Where the system has no entry, the message says what to install and where it is found, and there is no button.
