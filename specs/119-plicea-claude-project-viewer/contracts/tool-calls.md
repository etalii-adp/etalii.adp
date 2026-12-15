# Contract: a tool's own calls, events, kept data and secrets

For every tool, added in part A. No tool imports the core: the service side is `ToolServiceHost` (`src/tools/_service/tool-service.ts`), the page side is `ide-io`'s page face.

## Storage contract (`tools.proto`)

```proto
service Tools {
  // A call of one tool's service, by the item it is made for.
  rpc Call(ToolCallRequest) returns (ToolCallAnswer);
}
message ToolCallRequest {
  string project_id = 1;
  string item_id = 2;
  string kind = 3;      // the tool's kind, as adp/ai-anthropic-project
  string name = 4;      // the call's name, as the tool declares it
  string arguments = 5; // JSON, checked against the call's declared shape
}
message ToolCallAnswer {
  string answer = 1;    // JSON
}
// Told to every connection that holds an item of the kind open in the project.
message ToolEvent {
  string kind = 1;
  string topic = 2;     // the tool's own, as "threads" or "messages:<thread>"
  string body = 3;      // JSON
}
```

A call of a kind with no such call, or with arguments that do not fit, is refused (`invalid`) with a sentence; a refusal reaches Problems through the page face, never a notification. A call never answers a key.

## The service side

```ts
interface ToolCall<A, R> {
  readonly title: string;                 // for logs and Problems
  readonly arguments: JsonShape<A>;       // the same shape language as agent parameters
  run(args: A, at: ToolServiceHost & { call: StoreCall; project: OpenedProject; item: StoreNode }): Promise<R>;
}
interface ToolService { /* as today */ calls?: Record<string, ToolCall<unknown, unknown>> }

interface ToolServiceHost {
  secret(call: StoreCall, key: string): Promise<string | undefined>;   // own kind only, the account's or the host's
  setting(call: StoreCall, project: OpenedProject, key: string): Promise<string | boolean | undefined>;
  kept(call: StoreCall, name: string): Promise<string | null>;         // <data>/tools/<kind>/<account>/<name>
  keep(call: StoreCall, name: string, text: string): Promise<void>;
  forget(call: StoreCall, name: string): Promise<void>;
  push(project: OpenedProject, topic: string, body: unknown): void;    // a ToolEvent to the holders of the kind
  offered: { processes: boolean; network: boolean; ownComputer: boolean };
}
```

`name` of kept data is a relative path of plain segments; anything else is refused.

## The page side (`ide-io` page face, `host.service`)

```ts
call<R>(name: string, args: unknown): Promise<R>;            // for the open item; refusals go to Problems by the caller
on(topic: string, run: (body: unknown) => void): () => void;  // events of this kind in this project
```

## `ide-io` files

```ts
files.list(folder: string): Promise<{ name: string; folder: boolean; size: number; changed: number }[]>;
files.watch(folder: string, run: (names: string[]) => void): () => void;   // debounced to 250 ms
files.readFrom(path: string, at: number): Promise<Buffer>;                   // what a file holds from a byte on
```

A path is accepted when the program gave it, or when it is inside a folder a person named in a `folder` setting of the asking tool; `..` and links out of it are refused.

## Tool settings

```ts
interface ToolSetting {
  // as today, and:
  readonly kind: 'choice' | 'toggle' | 'text' | 'secret' | 'folder';
  readonly own?: true;                                   // only the person's and the host's levels
  readonly shownWhen?: { readonly key: string; readonly is: readonly string[] };
  readonly ownComputer?: true;                           // offered only by a program on a person's own computer
}
```

`own` settings are refused at the project's and workspace's levels by `rules.ts` and hidden there in the Settings dialog. A `folder` setting is `own` and `ownComputer` by itself.
