# Contract: The Kernel Interface of `library-jupyter`

```ts
type Way = 'page' | 'local' | 'address';
type Status = 'none' | 'starting' | 'idle' | 'busy' | 'dead';

interface KernelSpec { name: string; display: string; language: string; way: Way }

interface Kernel {
  readonly spec: KernelSpec;
  status(): Status;
  watch(changed: (status: Status) => void): () => void;
  /* runs code; outputs arrive in order as nbformat outputs (stream, display_data, execute_result, error), with
     update_display_data and clear_output(wait) applied by the caller */
  execute(code: string, out: (message: OutputMessage) => void): Promise<{ status: 'ok' | 'error' | 'aborted'; count: number | null }>;
  interrupt(): Promise<void>;
  restart(): Promise<void>;
  shutdown(): Promise<void>;
}

interface Ways {
  offered(): readonly Way[];             // what this host offers (FR-039), from ide-io's offer
  specs(way: Way): Promise<readonly KernelSpec[]>;
  start(spec: KernelSpec, notebook: { folder: string; files: FilesOfFolder }): Promise<Kernel>;
}
```

`OutputMessage` is the content of a protocol message of the types `stream`, `display_data`, `update_display_data`, `execute_result`, `error`, `clear_output`. The in-page kernel answers `specs('page')` with one spec, `python3`, display "Python 3.14 (in the page)". The default choice is FR-040's.
