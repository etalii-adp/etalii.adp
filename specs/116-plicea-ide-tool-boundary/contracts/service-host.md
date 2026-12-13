# Contract: The Service Faces of the System Tools

The service side of a tool (its `service/`, `disk/` and `kind.ts`) reaches Plicea only through `ServiceHost`, typed in `src/tools/_service/host.ts`. Store tools receive `StoreHost`, which extends it (spec 113).

```ts
export interface ServiceHost {
  readonly hierarchy: ServiceHierarchy;       // ide-hierarchy
  readonly collaboration: ServiceCollaboration; // ide-collaboration
  readonly git: ServiceGit;                   // ide-git
  readonly io: ServiceIo;                     // ide-io
  readonly settings: ServiceSettings;         // ide-settings
  readonly problems: ServiceProblems;         // ide-problems
  readonly agent: ServiceAgent;               // ide-agent
  readonly administration: ServiceAdministration; // ide-administration, the administration portal only
}
export interface ServiceIo {
  readonly files: IoFiles;         // paths inside the project's root or the account's data folder
  readonly processes: IoProcesses; // commands the tool declares, no shell, working folder inside the root
  readonly network: IoNetwork;     // hosts the tool declares
}
```

Rules:

1. A tool reaches a member only if its dependencies name the member's system tool (for `io`, the face: `ide-io/files`, `ide-io/processes`, `ide-io/network`); `test/unit/tool-interface.test.ts` reads every `host.<member>` use on the service side.
2. A member a host does not offer answers a refusal `{ unavailable: '<system tool>/<face>' }`, never a crash at start-up; the refusal of a step is reported in the Problems panel once.
3. `hierarchy`, `collaboration` and `settings` hand out types and pure functions; `git` hands out the git port of `src/core/git/port.ts` and the program's changelists, shelves and status readers, never a second way to run git.
4. A tool's statement takes the host as `service: ToolService | ((host: ServiceHost) => ToolService)`.
5. Types a tool uses only to describe its document (`DocumentIdentity`, `Sharing`, `SharedForm`, `Shared`, `Change`) are exported by the face's `public.ts`.

What each host offers is in [research R6](../research.md#r6---what-each-host-offers-of-ide-io).
