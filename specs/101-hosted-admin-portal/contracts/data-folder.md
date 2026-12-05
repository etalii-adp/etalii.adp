# Contract: The Data Folder

The form of the folder in which the data of all users is kept. Version 0.1. It is a project as `hosts/_experiments/hosted/project-format.md` has it, and that document holds for everything this one does not say. The key words **MUST**, **MUST NOT**, **SHOULD** and **MAY** are to be read as in RFC 2119 and RFC 8174.

## 1. The folder

```text
<data folder>/                      a git repository of its own
├── .adp                            kind adp/admin-portal@0.0.1
├── .gitignore
├── .gitattributes
├── users/
│   ├── .adp                        kind adp/admin-users@0.0.1
│   └── priya-nair/                 a user
│       ├── .adp                    kind adp/admin-user@0.0.1: the account and the settings
│       └── default/                a workspace
│           ├── .adp                kind adp/admin-workspace@0.0.1
│           ├── atlas-platform.adp  kind adp/admin-repository@0.0.1
│           └── atlas-platform/     the clone; ignored by the data folder's git
└── former/                         users that were deleted with their data kept; there once one was
    └── .adp                        kind adp/admin-users@0.0.1, name "Without a user"
```

The root folder **MUST** hold an `.adp` whose kind is `adp/admin-portal@0.0.1`. A folder whose root `.adp` is of another kind is no data folder.

## 2. `.gitignore` and `.gitattributes`

`.gitattributes` **MUST** hold `*.adp text eol=lf merge=union`.

`.gitignore` **MUST** hold these lines:

```text
.user.adp
preview.cache
/users/*/*/*/
/former/*/*/*/
```

The last two name every folder in a workspace. The data folder's git **MUST NOT** track a file below such a folder, and a program **MUST NOT** add one, as a file or as a submodule.

## 3. A user's `.adp`

The keys of a level's `.adp` (`id`, `name`, `kind`, `icon`, `colour`, `view`, `showAllFiles`, `children`), and after `kind` and what is chosen of `icon` and `colour` two keys of its own, each one line in flow style:

```yaml
id: 0a1b2c3d4e5f6a7b8c9d0e1f2
name: "Priya Nair"
kind: adp/admin-user@0.0.1
account: { email: "priya.nair@example.org", state: active, created: "2026-11-30T16:05:00Z" }
settings: { theme: dark, updateMethod: merge }
children:
  - { id: 0c5f1d3e8a9b47d2a6e0f1b2c, folder: default }
```

| Key | Holds |
| --- | --- |
| `account.email` | What the user signs in with. **MUST** be an email address, and **MUST** differ from that of every other user under `users/`, whatever its case |
| `account.state` | `active` or `locked` |
| `account.created` | When the account was made, as a time in UTC |
| `settings` | The user's settings that belong to no project, by the names the Identity service has for them; written when one is set, with the settings that say something and no other |

The `id` is the account's id. The file **MUST NOT** hold a password, anything made of one, a sign-in, a token or a key; a key the schema does not know is an error, as in every `.adp`.

A user's folder is named as `rules.ts` makes a name of the user's name (`slug`), with a number after it where the name is taken. It keeps its name when the user's name changes.

## 4. A workspace's `.adp`

The keys of a level's `.adp` and no other. Its children are its repositories:

```yaml
id: 0c5f1d3e8a9b47d2a6e0f1b2c
name: "Default"
kind: adp/admin-workspace@0.0.1
children:
  - { id: cj8pkwig2c0z648oyjl1ljawa, file: atlas-platform.adp }
```

## 5. A repository's file

A document that is an `.adp` of its own (`project-format.md`, section 11): the keys that identify it, and then:

```yaml
id: cj8pkwig2c0z648oyjl1ljawa
name: "atlas-platform"
kind: adp/admin-repository@0.0.1
folder: atlas-platform
added: "2026-12-01T09:12:00Z"
```

| Key | Holds |
| --- | --- |
| `folder` | The name of the clone's folder, in the workspace's folder. A name, never a path |
| `outside` | In place of `folder`: the whole path of a clone that is outside the data folder |
| `added` | When it was added, as a time in UTC |

Exactly one of `folder` and `outside` **MUST** be there. The file **MUST NOT** hold an address of a remote: what git says of the repository is asked of git.

## 6. What is on disk and not in a file

- A folder in a workspace that holds a `.git` and that no repository file names is a repository all the same. A program enters it, with a file of its own, the next time it writes in that workspace for any change, and **MUST NOT** write only to enter it.
- A repository file whose folder is gone is an error that names it (section 7).
- A folder under `users/` without an `.adp` is no user. It shows in the File System view and nowhere else.

## 7. Errors

Each is a row of the Problems that names the file, and the element cannot be changed with its tool until it is right, as for every `.adp`.

| What is wrong | What is said |
| --- | --- |
| A user's `.adp` without `account`, or with an `account` that lacks a key | "The account of this user is not complete: …" |
| Two users with one email | "Two users have the email …: … and …" Neither signs in until one is changed |
| A state that is neither `active` nor `locked` | "… is no state of an account." |
| A repository file with both or neither of `folder` and `outside` | "A repository is in a folder of its workspace, or outside the data folder." |
| A repository file whose folder is gone | "The folder … of this repository is gone." |
| A user under `users/` whose id no account has | A warning: "… cannot sign in until a password is set." |
| An account whose user folder is gone | "The folder of the user … (…) is gone.", said of `users/.adp` |

## 8. Merging

Every list entry is one line and `account` and `settings` are one line each, so git's union merge reads as section 7 of `project-format.md` says. Two `account` lines or two `settings` lines that differ are an error that names both.
