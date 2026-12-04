---
name: handle-secrets
description: "Use whenever a task involves a credential: an API key, password, access token, database connection string or secret URL. Covers storing one, making a script or tool config read one instead of a plain-text or .env file, and responding when one turns up pasted in a file, prompt or config. Gives commands the user runs to store values in the operating system's vault (Windows, macOS, Linux) and code that reads them so the agent never sees or prints them."
license: CC0-1.0
---

If `~/.agents/private/overlays/handle-secrets.md` exists, read it first; it holds the user's own additions to this skill.

# Handling secrets

A secret is any value that grants access: an API key, password, access token, database connection string, or a URL
with a key in it. The goal is that the value lives only in the operating system's own vault and in the memory of the
program that uses it. It never passes through the chat, the agent's tool output, a file in the project, or a log.

## Rules

- **Never ask for, look at, print, log or commit a secret value.** That includes reading a `.env` file or config to
  "check" a key, echoing a variable, and printing a value's first few characters.
- **The user stores the value themselves**, in a terminal window they open:
  - Windows: **PowerShell** (Start menu, type "PowerShell"). Not Command Prompt.
  - macOS: **Terminal** (Applications > Utilities).
  - Linux: any terminal.

  Tell them plainly: **do not paste the value into the chat.** Give them the store command with the name filled in;
  the command prompts for the value, which they paste at the prompt.
- **Each secret has a name** in capital letters, digits and underscores, such as `ZOTERO_API_KEY`. The name is not
  secret; use it freely in code, chat and documentation.
- **Code reads the value by name at run time** and passes it straight to the library or tool that needs it.

## The vault on each system

| | Windows | macOS | Linux |
|---|---|---|---|
| Where | One encrypted file per secret, `%LOCALAPPDATA%\secrets\NAME.txt`, readable only by the same Windows account on the same computer | The login Keychain | The desktop keyring (GNOME Keyring, KWallet) through `secret-tool`; on a server without one, a file only the user can read |
| Shells | Windows PowerShell 5.1 and PowerShell 7 | bash and zsh (same commands) | bash and zsh (same commands) |
| Commands | [references/windows.md](references/windows.md) | [references/macos.md](references/macos.md) | [references/linux.md](references/linux.md) |

Each reference gives the store, read, check, list and delete commands, and a `get_secret(name)` function for Python
and for R. Copy the function into the project rather than writing a new one. Find out which system the user is on
before giving commands; do not guess.

Quick reference (replace `NAME`):

```powershell
# Windows, store (prompts; works in 5.1 and 7)
$name = 'NAME'; $dir = Join-Path $env:LOCALAPPDATA 'secrets'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Read-Host -AsSecureString "Paste the value for $name, then press Enter" | ConvertFrom-SecureString | Set-Content -Path (Join-Path $dir "$name.txt")
```

```bash
# macOS, store or replace (prompts twice)
security add-generic-password -a "$USER" -s NAME -D agent-secret -U -w

# Linux, store or replace (prompts)
secret-tool store --label=NAME service agent-secrets name NAME
```

## Using a secret in code

- Read it into a variable with the `get_secret` function from the reference, pass the variable to the library, and
  let it go out of scope. Do not print it, write it to a file, include it in an error message, or log a request URL
  that contains it.
- When a tool wants the secret in an environment variable, set the variable **for that child process only**, not for
  the user's whole account:
  - Python: `subprocess.run(cmd, env={**os.environ, "NAME": get_secret("NAME")})`
  - R: `withr::with_envvar(c(NAME = get_secret("NAME")), system2(...))`, or `Sys.setenv()` before the call and
    `Sys.unsetenv()` right after it.
  - bash or zsh: `NAME="$(security find-generic-password -a "$USER" -s NAME -w)" sometool args` (macOS) or
    `NAME="$(secret-tool lookup service agent-secrets name NAME)" sometool args` (Linux). The prefix applies to that
    one command.
  - PowerShell: set `$env:NAME`, run the tool, and remove it in a `finally` block (see the Windows reference).
- Never put a secret on a command line as an argument: other programs on the computer can read command lines.
- When you run code that uses a secret, check that its output and any log it writes do not include the value. If one
  might, change the code before running it.

## Moving a plain-text secret into the vault

When a key is hard-coded in a script, sits in a `.env` file, or is in a tool's config file:

1. **Find it without displaying it.** Search for the variable or setting name (for example `API_KEY` or `token`)
   with a command that shows file names and line numbers only, not the matching text. Tell the user where it is by
   file and line; never quote the line.
2. **Give the user the store command** with a name filled in, and ask them to copy the value from that file into the
   prompt themselves.
3. **After they confirm it is stored, change the code** to call `get_secret("NAME")`, and delete the plain value from
   the file. For a `.env` file, delete the line, and delete the file once it is empty. If the project keeps `.env`
   files, make sure `.env` is listed in `.gitignore`.
4. **Run the code once** to confirm it reads the value, without printing it.
5. If the plain value was ever shared, synced, or committed to version control, treat it as exposed (next section).

If a tool can only read its key from a config file, say so, store the key in the vault anyway, and tell the user the
file copy remains a plain-text copy they must protect.

## When a secret has been exposed

If a value appears in a file, the chat, a log, terminal output or a commit:

- **Do not repeat it**, quote it, or include it in a summary.
- **Remove it from the file** you can reach, and replace its use with `get_secret`.
- **Tell the user to revoke the key and create a new one at its source**, the service's own website or account
  settings, then store the new one in the vault. Removing it from the file does not make the old value safe.
- **Tell the user it may persist in history**: version control history, chat logs, terminal scrollback, synced or
  backed-up copies. Say only that; do not attempt to rewrite history yourself.
