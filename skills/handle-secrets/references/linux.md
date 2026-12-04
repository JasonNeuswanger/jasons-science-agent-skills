# Secrets on Linux

On a desktop, each secret goes in the desktop keyring (GNOME Keyring or KWallet) through `secret-tool`, with two
attributes: `service agent-secrets` and `name NAME`. The commands are the same in bash and zsh.

`secret-tool` may need installing: `sudo apt install libsecret-tools` (Debian, Ubuntu), `sudo dnf install libsecret`
(Fedora), or ask the computer's administrator.

## Store or replace (the user runs this)

The user opens a terminal, pastes this line with the name filled in, and pastes the value at the prompt. Nothing is
shown while they paste. Storing again with the same name replaces the value.

```bash
secret-tool store --label=ZOTERO_API_KEY service agent-secrets name ZOTERO_API_KEY
```

## Check, list, delete (safe for the agent to run; no values shown)

```bash
secret-tool lookup service agent-secrets name ZOTERO_API_KEY >/dev/null 2>&1 && echo stored || echo missing
secret-tool search --all service agent-secrets 2>&1 | grep '^attribute\.name = '     # list names only
secret-tool clear service agent-secrets name ZOTERO_API_KEY                           # delete
```

`secret-tool search` prints values too; the `grep` keeps only the name lines. Never run it without the filter.

## Read in the shell

`secret-tool lookup service agent-secrets name ZOTERO_API_KEY` prints the value, so never run it bare. Use it only
inside a substitution that hands the value to one command:

```bash
ZOTERO_API_KEY="$(secret-tool lookup service agent-secrets name ZOTERO_API_KEY)" sometool --sync
```

## Read from Python

```python
import subprocess


def get_secret(name):
    """Return the secret stored under `name`. Never print or log the result."""
    result = subprocess.run(
        ["secret-tool", "lookup", "service", "agent-secrets", "name", name],
        capture_output=True, text=True,
    )
    if result.returncode != 0 or not result.stdout:
        raise RuntimeError(f"Could not read secret {name}; store it first (see handle-secrets).")
    return result.stdout.rstrip("\n")
```

## Read from R

```r
get_secret <- function(name) {
  out <- suppressWarnings(system2(
    "secret-tool", c("lookup", "service", "agent-secrets", "name", shQuote(name)),
    stdout = TRUE, stderr = FALSE
  ))
  if (!is.null(attr(out, "status")) || length(out) != 1 || !nzchar(out)) {
    stop("Could not read secret ", name, "; store it first (see handle-secrets).")
  }
  out
}
```

## Servers without a keyring (weaker)

Over SSH, or on a computer with no desktop session, `secret-tool` fails because there is no keyring service (errors
mention D-Bus or "Cannot autolaunch"). The fallback is a plain file only the user's account can read. It is **not
encrypted**: anyone with administrator access, or a copy of the disk or a backup, can read it. Use it only when the
keyring is unavailable.

Store (the user runs this; nothing is shown while pasting):

```bash
mkdir -p ~/.config/agent-secrets && chmod 700 ~/.config/agent-secrets
printf 'Paste the value for ZOTERO_API_KEY, then press Enter: '; IFS= read -rs v; echo
( umask 077; printf '%s' "$v" > ~/.config/agent-secrets/ZOTERO_API_KEY ); unset v
```

Check, list and delete:

```bash
test -s ~/.config/agent-secrets/ZOTERO_API_KEY && echo stored || echo missing
ls ~/.config/agent-secrets
rm ~/.config/agent-secrets/ZOTERO_API_KEY
```

Read in Python with `Path.home() / ".config" / "agent-secrets" / name`, and in R with
`readLines(file.path(path.expand("~"), ".config", "agent-secrets", name), warn = FALSE)`; strip any trailing newline in
both. Never `cat` the file.
