# Secrets on Windows

Each secret is a file, `%LOCALAPPDATA%\secrets\NAME.txt`, holding the value encrypted with Windows' data protection
(DPAPI). Only the same Windows account on the same computer can decrypt it; copying the file to another computer or
account gives an unreadable file. The commands work in Windows PowerShell 5.1 (built into Windows) and PowerShell 7.

Always build paths from `$env:LOCALAPPDATA` or `$env:USERPROFILE`, never `$HOME` or `~`: on some managed computers
those point at a network drive.

## Store or replace (the user runs this)

The user opens **PowerShell** (Start menu, type "PowerShell"; not Command Prompt), pastes these lines with the name
filled in, and pastes the value at the prompt. The prompt shows asterisks. In the classic blue PowerShell window,
right-click pastes; in Windows Terminal, Ctrl+V does.

```powershell
$name = 'ZOTERO_API_KEY'
$dir = Join-Path $env:LOCALAPPDATA 'secrets'
New-Item -ItemType Directory -Force -Path $dir | Out-Null
Read-Host -AsSecureString "Paste the value for $name, then press Enter" | ConvertFrom-SecureString | Set-Content -Path (Join-Path $dir "$name.txt")
```

Running it again with the same name replaces the value.

## Check, list, delete (safe for the agent to run; no values shown)

```powershell
Test-Path (Join-Path $env:LOCALAPPDATA 'secrets\ZOTERO_API_KEY.txt')                      # stored?
Get-ChildItem (Join-Path $env:LOCALAPPDATA 'secrets') -Filter *.txt | ForEach-Object BaseName   # list names
Remove-Item (Join-Path $env:LOCALAPPDATA 'secrets\ZOTERO_API_KEY.txt')                    # delete
```

## Read in PowerShell

Windows PowerShell 5.1 (also works in 7):

```powershell
function Read-StoredSecret([string]$Name) {
    $path = Join-Path (Join-Path $env:LOCALAPPDATA 'secrets') "$Name.txt"
    $secure = Get-Content -LiteralPath $path -ErrorAction Stop | ConvertTo-SecureString
    $bstr = [Runtime.InteropServices.Marshal]::SecureStringToBSTR($secure)
    try { [Runtime.InteropServices.Marshal]::PtrToStringBSTR($bstr) }
    finally { [Runtime.InteropServices.Marshal]::ZeroFreeBSTR($bstr) }
}
```

PowerShell 7 only:

```powershell
function Read-StoredSecret([string]$Name) {
    $path = Join-Path (Join-Path $env:LOCALAPPDATA 'secrets') "$Name.txt"
    Get-Content -LiteralPath $path -ErrorAction Stop | ConvertTo-SecureString | ConvertFrom-SecureString -AsPlainText
}
```

Use it without displaying it, and give an environment variable only to the tool that needs it:

```powershell
$key = Read-StoredSecret 'ZOTERO_API_KEY'        # assign; never let the value print to the console
$env:ZOTERO_API_KEY = $key
try { & sometool --sync }                         # the tool reads the variable
finally { Remove-Item Env:ZOTERO_API_KEY }
```

## Read from Python

Works whether Python was started from Windows PowerShell, PowerShell 7, Command Prompt or an editor. Removing
`PSModulePath` matters: when Python is started from a PowerShell 7 window, that variable points Windows PowerShell 5.1
at PowerShell 7's modules and the call fails.

```python
import os
import re
import subprocess


def get_secret(name):
    """Return the secret stored under `name`. Never print or log the result."""
    if not re.fullmatch(r"[A-Za-z0-9_]+", name):
        raise ValueError("Secret names use letters, digits and underscores only.")
    ps = (
        "$ErrorActionPreference = 'Stop'; "
        f"$p = Join-Path (Join-Path $env:LOCALAPPDATA 'secrets') '{name}.txt'; "
        "$s = Get-Content -LiteralPath $p | ConvertTo-SecureString; "
        "(New-Object System.Management.Automation.PSCredential('x', $s)).GetNetworkCredential().Password"
    )
    env = {k: v for k, v in os.environ.items() if k.upper() != "PSMODULEPATH"}
    result = subprocess.run(
        ["powershell", "-NoProfile", "-NonInteractive", "-Command", ps],
        capture_output=True, text=True, env=env,
    )
    if result.returncode != 0:
        raise RuntimeError(f"Could not read secret {name}; store it first (see handle-secrets).")
    value = result.stdout.rstrip("\r\n")
    if not value:
        raise RuntimeError(f"Secret {name} is empty.")
    return value
```

## Read from R

```r
get_secret <- function(name) {
  stopifnot(grepl("^[A-Za-z0-9_]+$", name))
  ps <- paste0(
    "$ErrorActionPreference = 'Stop'; ",
    "$p = Join-Path (Join-Path $env:LOCALAPPDATA 'secrets') '", name, ".txt'; ",
    "$s = Get-Content -LiteralPath $p | ConvertTo-SecureString; ",
    "(New-Object System.Management.Automation.PSCredential('x', $s)).GetNetworkCredential().Password"
  )
  old <- Sys.getenv("PSModulePath", unset = NA)
  Sys.unsetenv("PSModulePath")
  on.exit(if (!is.na(old)) Sys.setenv(PSModulePath = old))
  out <- suppressWarnings(system2(
    "powershell",
    c("-NoProfile", "-NonInteractive", "-Command", shQuote(ps, type = "cmd")),
    stdout = TRUE, stderr = FALSE
  ))
  out <- sub("\r$", "", out)
  if (!is.null(attr(out, "status")) || length(out) != 1 || !nzchar(out)) {
    stop("Could not read secret ", name, "; store it first (see handle-secrets).")
  }
  out
}
```

## Managed computers (Constrained Language Mode)

Some agency computers run PowerShell in Constrained Language Mode, which blocks the `[Runtime.InteropServices.Marshal]`
calls in the 5.1 function above with "Method invocation is supported only on core types in this language mode". Check
with `$ExecutionContext.SessionState.LanguageMode`. In that case:

- Read with the credential route the Python and R functions already use, which avoids the blocked calls:

  ```powershell
  $secure = Get-Content -LiteralPath (Join-Path $env:LOCALAPPDATA 'secrets\ZOTERO_API_KEY.txt') | ConvertTo-SecureString
  $key = (New-Object System.Management.Automation.PSCredential('x', $secure)).GetNetworkCredential().Password
  ```

  The PowerShell 7 function also avoids them, if PowerShell 7 is installed.
- If that is blocked too, Windows Credential Manager through the `CredentialManager` PowerShell module is an
  alternative where IT allows installing it (`Install-Module CredentialManager -Scope CurrentUser`; Windows PowerShell
  5.1 only).
- Otherwise, ask IT which credential store they approve. Do not try to switch the language mode or change the
  execution policy.
