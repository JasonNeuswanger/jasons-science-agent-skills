# Secrets on macOS

Each secret is a password item in the user's login Keychain, with the secret's name as the service and the user's
account name as the account. The commands are the same in zsh (the default shell) and bash.

## Store or replace (the user runs this)

The user opens **Terminal** (Applications > Utilities > Terminal), pastes this line with the name filled in, and
pastes the value at each of the two prompts. Nothing is shown while they type or paste.

```bash
security add-generic-password -a "$USER" -s ZOTERO_API_KEY -D agent-secret -U -w
```

`-w` must come last, with no value after it, so `security` prompts instead of taking the value on the command line,
where it would land in shell history. `-U` replaces an existing item of the same name. `-D agent-secret` tags the item
so the list command below can find it.

## Check, list, delete (safe for the agent to run; no values shown)

```bash
security find-generic-password -a "$USER" -s ZOTERO_API_KEY >/dev/null 2>&1 && echo stored || echo missing
security delete-generic-password -a "$USER" -s ZOTERO_API_KEY >/dev/null
```

List the names stored with this skill's tag (the dump prints item attributes, never values, unless given `-d`):

```bash
security dump-keychain | awk -F'"' '/^keychain:/{if(d=="agent-secret")print s; d="";s=""} /"desc"<blob>=/{d=$4} /"svce"<blob>=/{s=$4} END{if(d=="agent-secret")print s}'
```

The user can also search for "agent-secret" in the Keychain Access app.

## Read in the shell

```bash
security find-generic-password -a "$USER" -s ZOTERO_API_KEY -w
```

This prints the value, so never run it bare. Use it only inside a substitution that hands the value to one command:

```bash
ZOTERO_API_KEY="$(security find-generic-password -a "$USER" -s ZOTERO_API_KEY -w)" sometool --sync
```

**First read from a new program:** macOS may show a dialog asking whether that program (Terminal, Python, R) may use
the item. The user should choose **Always Allow** for a program they trust; **Deny** makes the read fail. If a script
runs unattended, have the user run it once interactively first to answer the dialog.

## Read from Python

```python
import getpass
import subprocess


def get_secret(name):
    """Return the secret stored under `name`. Never print or log the result."""
    result = subprocess.run(
        ["security", "find-generic-password", "-a", getpass.getuser(), "-s", name, "-w"],
        capture_output=True, text=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"Could not read secret {name}; store it first (see handle-secrets).")
    return result.stdout.rstrip("\n")
```

## Read from R

```r
get_secret <- function(name) {
  out <- suppressWarnings(system2(
    "security",
    c("find-generic-password", "-a", shQuote(Sys.getenv("USER")), "-s", shQuote(name), "-w"),
    stdout = TRUE, stderr = FALSE
  ))
  if (!is.null(attr(out, "status")) || length(out) != 1 || !nzchar(out)) {
    stop("Could not read secret ", name, "; store it first (see handle-secrets).")
  }
  out
}
```
