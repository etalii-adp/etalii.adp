# Contract: work a tool does beside the service

Work that takes longer than an answer may, done in a worker. General, for every tool.

## In the tool's folder

`worker/worker.ts` exports `work`:

```ts
export const work: ToolWork = {
  run: (request: unknown) => unknown | Promise<unknown>,
};
```

Request and answer are plain data that can be copied between threads. The code reaches no file, no network and no page. It is built as one self-contained file, `worker.js`, named `worker` in `tool.json`. A package without it stays valid.

## On the service

A check, a call and an agent function are handed `worker`:

```ts
interface ToolWorkers {
  /* asks the worker of a tool; tool is the asking tool itself or one it needs */
  ask: <R>(tool: string, request: unknown, options?: { signal?: AbortSignal; timeoutMs?: number }) => Promise<R>;
}
```

- The first ask starts the worker; it is kept for the next and ended after five minutes without one, and when its version is unloaded.
- One ask runs at a time per tool and project. Ending one through `signal` before it began takes it out of the queue; one that runs is let finish and its answer dropped.
- A worker that fails or passes its time is ended and the ask is refused with a sentence. The next ask starts a new one.

## Where it runs

| Place | Worker |
| --- | --- |
| Program | `worker_threads`, from the code as text, with a limit on its memory |
| Online version | A dedicated worker of a connected page. The service asks a page over its control port to start it and is handed a port to it |
| Unit tests | In the same thread, from the source |

A page that closes loses its worker; the ask is made again of another page, once, and waits for one where none is connected.
