# Contract: Faces Made for Every Tool (`ide-io`)

`ide-io` (`src/tools/ide/ide-io/service/public.ts`) runs commands to their end and asks https hosts. Running Jupyter needs a process that keeps running and a WebSocket. Both are offered to every tool that declares what it uses, and refused where the host does not offer processes or a network, as `run` and `ask` are.

## A process that keeps running

```ts
processesOf(tool).start(command: string, args: readonly string[], within: RunIn & { env?: Readonly<Record<string, string>> }): Started

interface Started {
  readonly lines: (from: 'out' | 'err', line: (text: string) => void) => () => void; // what it writes, line by line
  readonly ended: Promise<{ code: number | null }>;
  stop(): Promise<void>; // SIGTERM, then SIGKILL after 5 s
}
```

- `command` is one the tool declares in `io.commands`; no shell; `within` as for `run`. `env` adds variables (a token travels so, never as an argument).
- Every process a tool started is stopped when the program stops.
- Refused, with the reason, where `offer.processes` is false.

## A socket

```ts
socketsOf(tool, configured?: readonly string[]).open(address: string, protocols?: readonly string[], headers?: Readonly<Record<string, string>>): Promise<Socket>
```

- `address` is `wss://` to a host the tool declares (or, with `configuredHosts`, one the person's own settings name), or `ws://127.0.0.1:<port>` / `ws://localhost:<port>` to the loopback alone.
- `Socket` is the wire's (`src/core/service/backends/common/wire/socket.ts`): text frames are sent and received as UTF-8 bytes.
- `headers` may carry `Authorization`; they are never logged.
- Refused, with the reason, where `offer.network` is false (the loopback is allowed whenever processes are).

## The kernel channel between page and service

The tool's service offers its page a channel per kernel through the tool's own service calls (as other tools' services answer their pages): `kernelspecs(way)`, `start(way, spec, folder)`, `send(kernel, message)`, `messages(kernel)` as a stream, `interrupt`, `restart`, `shutdown`. The token of Jupyter on this computer never leaves the service.
