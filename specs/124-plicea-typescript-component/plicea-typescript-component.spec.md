# Feature Specification: The TypeScript Component Compiles in Plicea

**Feature Branch**: `features/124-plicea-typescript-component` (written on a cloud session's branch, `claude/project-thread-6azqlf`)

**Created**: 2026-12-24

**Status**: Approved by Peter on a card (2026-12-24, 11:46 UTC, "Approve, write the plan")

**Input**: Peter, 2026-12-24 10:44 UTC: "Can the "TypeScript component" tool be made as a compiling variant? i.e. it now defines web/client based controls, right?" On a card of the same day he chose "Yes, extend the existing tool": type-check online and locally, a real build on the person's own computer, no live preview yet.

## Context

Plicea's TypeScript component (`adp/component-tscript`) is a folder of `.ts` and `.tsx` files, shown as a canvas of its sources, tests and stories. It says nothing about whether that code is right: a misspelled property or a call with the wrong arguments looks the same as code that works, and nothing can be built from it. The person finds out in another program.

It is not limited to web controls. Its one example, the Live outage map, is a React component, but the tool takes any TypeScript. The tool meant for web controls, Component (`adp/component-web`), is a separate one and is not changed here.

The Node.js Project tool (`adp/code-nodejs-project`) already installs and builds a package on a person's own computer and lists the compiler's errors in the Problems. The TypeScript component gets the same build, and besides it something no code tool of Plicea has yet: type-checking with nothing installed, also in the online version.

| | Online version | Plicea on one's own computer |
| --- | --- | --- |
| Type-check, with errors in the Problems | Yes, with the limits of FR-009 and FR-010 | Yes, with the types of the packages that are installed |
| Build | No | Yes, with the component's own compiler and build script |
| Live preview | Not in this feature | Not in this feature |

## User Scenarios & Testing *(mandatory)*

### User Story 1 - A person sees type errors while working on a component (Priority: P1)

A person opens a TypeScript component, in the online version or on their own computer, and changes a file so that it passes text where a number is expected. The Problems lists the error with its file, line and column. Choosing it opens the file at that place. They correct the code and the error goes away. They installed nothing and pressed nothing.

**Why this priority**: it is the core of what was asked, works everywhere Plicea runs, and is useful without the build.

**Independent Test**: in the online version, make and correct one type error in the example component, and follow the Problems.

**Acceptance Scenarios**:

1. **Given** a component without type errors, **When** it is opened, **Then** the Problems lists no error of it, and its canvas says that it was checked and no error was found.
2. **Given** a component, **When** a change makes a file wrong in itself or in another file that uses it, **Then** the Problems lists each error at the file, line and column where it is.
3. **Given** a listed error, **When** the person chooses it, **Then** the file opens with that place in sight.
4. **Given** a listed error, **When** the code is corrected, from any source, **Then** the error is no longer listed.
5. **Given** a file changed by the agent, a collaborator, git or another program, **When** the change arrives, **Then** the component is checked as after the person's own edit.

---

### User Story 2 - A person builds a component on their own computer (Priority: P1)

A person using Plicea on their own computer presses Build on the component. If its packages are not installed, they are installed first. The component's own build script runs, its output is shown as it arrives, and at the end Plicea says whether the build succeeded. Errors the compiler reports are in the Problems. The built files are in the folder the component's own settings name.

**Why this priority**: this is the "compiling" that produces something other code can use, and the check alone does not prove that the component builds.

**Independent Test**: build the example component on a computer with Node.js, and compare the result with running its build script by hand.

**Acceptance Scenarios**:

1. **Given** a component with a build script, **When** the person presses Build, **Then** that script runs with the compiler the component depends on, and leaves the same files as when it is run by hand.
2. **Given** packages that are not installed, **When** the person presses Build, **Then** they are installed first, and a failed installation stops the build and is reported.
3. **Given** code with a type error, **When** it is built by a script that checks types, **Then** the build ends as failed and the error is in the Problems, once, also when the check found it too.
4. **Given** a running build, **When** the person presses Stop, **Then** it and everything it started end.
5. **Given** the online version, **When** the person looks for Build, **Then** it is shown as not available, with one line saying that building needs Plicea on one's own computer.

---

### User Story 3 - A person new to Plicea starts a component (Priority: P2)

A person adds a TypeScript component from the Toolbox or the New menu. It holds a small working source file and the settings a component needs. It has no errors, and on their own computer it builds at once.

**Why this priority**: today a new component is an empty folder, and someone who does not know how a TypeScript package is set up cannot compile it.

**Independent Test**: someone who has not used Plicea adds a component, breaks and corrects it, and builds it, without help.

**Acceptance Scenarios**:

1. **Given** a project, **When** a person adds a TypeScript component, **Then** it is checked without an error and needs no setting.
2. **Given** that component on a computer with Node.js, **When** the person presses Build, **Then** the build succeeds.

---

### User Story 4 - The agent and a collaborator work on the same component (Priority: P2)

The person asks the agent to add a property to a component. The agent makes the change, asks for the errors, corrects a place it missed, and reports that none is left. A colleague in the same collaboration sees the same errors come and go.

**Why this priority**: every change to a tool of Plicea keeps the agent and collaboration in step with what a person can do.

**Independent Test**: have the agent repair a component with a known error; compare the Problems of two people in one collaboration.

**Acceptance Scenarios**:

1. **Given** a component with errors, **When** the agent asks for them, **Then** it gets each with its file, line, column, code and message.
2. **Given** the agent on a person's own computer, **When** it builds the component, **Then** it follows the same rules as for a Node.js Project.
3. **Given** a collaboration, **When** one participant's edit causes an error, **Then** every participant sees it.

### Edge Cases

- **A component without a `tsconfig.json`**: it is checked with strict defaults that the documentation names, and nothing is written into the folder.
- **A `tsconfig.json` that cannot be read or has an unknown option**: the Problems names the place, and the rest is checked as far as it can be.
- **A component inside a larger package**, with no `package.json` of its own: it is checked; Build is unavailable, with one line that says a component is built by its own `package.json`.
- **A `package.json` without a build script**: Build is unavailable, with one line that says how to add one.
- **Node.js is not found**: Build says so and points to the Node.js settings; checking goes on.
- **A component linked from another repository at a fixed version**: it is checked and read-only as today; it is not built, because a build writes in its folder.
- **A file importing one outside the component but in the project**: it is followed. One outside the project is not read, and is reported as not found.
- **A very large component**: the page stays usable while it is checked, and an edit made meanwhile replaces the check under way.
- **An older or newer compiler in the component than the one that checks**: their findings can differ; both results name the version that gave them.
- **A component without a TypeScript file**, such as one the agent just added: nothing is checked and nothing is reported, also when its `tsconfig.json` names files that are not there yet.

## Requirements *(mandatory)*

### Functional Requirements

**The tool**

- **FR-001**: The existing TypeScript component tool **MUST** get this; no second tool or kind is added. Existing components **MUST** open as they do now, with no change to their files.
- **FR-002**: Its canvas of sources, tests and stories **MUST** stay, and **MUST** also show the state of the last check and of the last build: running, no errors, or the number of errors.
- **FR-003**: It **MUST** serve any TypeScript component, of the web or not, with or without React.

**Checking**

- **FR-004**: A component **MUST** be type-checked when it is opened and whenever one of its files changes, whoever changed it, in the online version and on a person's own computer, with nothing to install or start.
- **FR-005**: The check **MUST** cover the files and follow the compiler options that the component's `tsconfig.json` names, including one it extends within the project.
- **FR-006**: Every error **MUST** be listed in the Problems, never as a notification, with its file, line, column, the compiler's code and its message, and choosing it **MUST** open the file at that place.
- **FR-007**: The check **MUST NOT** run any code of the component or of its packages, start any program found in the project, or write any file. It therefore uses a compiler that comes with Plicea, never the component's own.
- **FR-008**: On a person's own computer the check **MUST** use the types of the packages that are installed for the component.
- **FR-009**: In the online version, and where packages are not installed, the types of the language, the browser and React **MUST** be available without them.
- **FR-010**: Packages whose types are not available **MUST** be reported once per component, in one warning that names them all, and **MUST NOT** cause further errors where the code uses them.
- **FR-011**: Imports of files that are not code, such as styles and images, **MUST NOT** be reported when the file is there.
- **FR-012**: What the check needs **MUST** be loaded only once a project holds a TypeScript component that is checked, so that other users of Plicea do not wait for it.
- **FR-013**: A person **MUST** be able to switch the check off for a project in the tool's settings, on by default. Switched off, its findings leave the Problems.

**Building**

- **FR-014**: On a person's own computer, Build **MUST** run the component's own build script, with the compiler and packages it depends on, following the Node.js settings a person already has in Plicea.
- **FR-015**: Install, Build and Stop **MUST** be offered from the component and from the run configurations of the title bar, behave as those of a Node.js Project, and show the output as it arrives.
- **FR-016**: Opening, checking or changing a component **MUST NEVER** start an installation or a build: only a person's act does, or the agent's under FR-020.
- **FR-017**: What the compiler reports during a build **MUST** be listed in the Problems, and an error that the check found as well **MUST** be listed once.
- **FR-018**: Where a build is not possible, Build **MUST** be shown as unavailable with one line that says why and what would make it possible.

**Agent, collaboration, new components, example and documentation**

- **FR-019**: The agent **MUST** be able to read a component's errors and the state of its last check and build, through functions with a title, an effect and typed, validated parameters.
- **FR-020**: The agent **MUST** be able to build a component where a person can, under the same permissions as building a Node.js Project.
- **FR-021**: The results of checks and builds **MUST** be shared with everyone in a collaboration; a guest **MUST NOT** be able to start a build on the host's computer unless a guest can do so for a Node.js Project.
- **FR-022**: A component a person adds **MUST** start with a small working source file and the settings that FR-004 and FR-014 need; one the agent adds **MUST** start empty but for those settings.
- **FR-023**: The example component, the Live outage map, **MUST** be made to install, check and build without errors. Today it depends on a package that does not exist.
- **FR-024**: The tool's page and documentation **MUST** say what is checked and built, where, with which compiler, and what is not checked when packages are missing.

### Key Entities

- **TypeScript component**: a folder with TypeScript sources and, optionally, a `package.json` and a `tsconfig.json`; the item in the hierarchy.
- **Finding**: one error or warning, with its file, line, column, code, message and the check or build it came from.
- **Check result**: the state of the last check, its findings, the packages whose types were missing, and the version of the compiler.
- **Build result**: the state of the last build, its output, its findings and the version of the compiler.

## Success Criteria *(mandatory)*

### Measurable Outcomes

- **SC-001**: In the online version, a person who has never used Plicea opens the example component, makes a type error and finds it in the Problems within one minute, without help or an installation.
- **SC-002**: After an edit in the example component, the Problems is up to date within 2 seconds, and within 5 seconds of first opening it on a common broadband connection.
- **SC-003**: For a test set of components with known errors, whose packages are installed, the check lists the same errors at the same places as the same version of the compiler run by hand, with none missing and none added.
- **SC-004**: The example component builds on Windows, macOS and Linux with one press, and its files equal those of the same script run by hand.
- **SC-005**: The example component and a newly added one show no errors, online and on a person's own computer.
- **SC-006**: A person who opens a project without a TypeScript component downloads nothing more than before this feature.
- **SC-007**: Typing in a file of a component of 200 source files shows no noticeable delay while it is checked.

## Assumptions

- "Compiling" means type-checking plus a real build. A live preview of web controls is left out by Peter's choice, and would be a feature of its own.
- The Component tool (`adp/component-web`) stays as it is.
- Running a component's tests and its stories is left out. The Node.js Tests tool already runs tests of Node.js's own test runner.
- A build needs Node.js on the person's computer, as the Node.js tools do, and Plicea does not install it.
- The compiler that comes with Plicea can differ in version from the component's own. The build has the last word on whether the component compiles.
- The check covers TypeScript only: no lint rules, no formatting.
- A specification only: the plan and the tasks follow after Peter's approval.
