# Install and update procedure (for the agent)

You are an AI agent installing or updating these skills on the user's computer because the user pasted the
install block from the README. Follow these steps in order. Before each command, say in one plain sentence what it
does. Never change system or security settings, including PowerShell's execution policy, to get past a failure:
stop and tell the user what failed. Never print the contents of files that may hold passwords or keys.

Paths below use `~` for the home folder. On Windows that is `$env:USERPROFILE` (not `$HOME`, which some managed
computers point at a network drive). `~/.agents/core` is this repository; `~/.agents/private` is the user's own
layer.

## 1. Check what is here

- Operating system and shell. On Windows, note whether this is Windows PowerShell 5.1 or PowerShell 7.
- Whether `~/.agents/core` now holds this repository with `INSTALL.md` directly inside it. If you unpacked a zip
  file, GitHub puts everything inside one extra folder (`jasons-science-agent-skills-main`); move its contents up
  into `~/.agents/core` and remove the empty folder.
- **First install or update:** it is an update if `~/.agents/private/.synced-version` exists. For an update, skip
  to step 6.

Downloading without git, in Windows PowerShell 5.1:

```powershell
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Invoke-WebRequest -UseBasicParsing -Uri https://github.com/JasonNeuswanger/jasons-science-agent-skills/archive/refs/heads/main.zip -OutFile "$env:TEMP\agent-skills.zip"
Expand-Archive -Path "$env:TEMP\agent-skills.zip" -DestinationPath "$env:TEMP\agent-skills" -Force
```

On an update without git, replace `~/.agents/core` completely with the new copy (delete it, then move the new one
in), so skills removed upstream disappear.

## 2. Ask which tools the user uses

Suggest the ones you can see are installed, and ask the user to confirm or correct: **copilot** (GitHub Copilot in
VS Code, the Copilot app or command line), **claude** (Claude Code), **codex** (OpenAI Codex), **posit** (Posit
Assistant in Positron). Create `~/.agents/private/` and write their answer to `~/.agents/private/tools.txt`, one
name per line, starting from `~/.agents/core/templates/private/tools.txt`.

## 3. Assess the user's existing instructions before changing anything

Read each of these that exists, for the chosen tools:

| Tool | Files |
|---|---|
| claude | `~/.claude/CLAUDE.md` (note if it is a link), skills in `~/.claude/skills` |
| codex | `~/.codex/AGENTS.md`, `~/.codex/AGENTS.override.md` (if this exists, Codex ignores `AGENTS.md`) |
| copilot | `~/.copilot/copilot-instructions.md`, files in `~/.copilot/instructions/`, skills in `~/.copilot/skills` |
| posit | `~/.posit/assistant/AGENTS.md` |

Also look for existing skills named like ours (`write-technical-prose`, `write-how-to-guides`,
`library-to-zotero`, `zotero-reference-standards`, `consult-external-models`, `handle-secrets`) in
`~/.agents/skills` and the folders above.

Then tell the user which case applies, in plain language, and ask before doing anything:

- **Nothing of substance** (the files are missing, empty, or only defaults): say so; their copies will be kept in
  `~/.agents/private/imported/` and the files replaced.
- **Content worth keeping:** recommend "keep both": their text goes into `~/.agents/private/PRIVATE.md` (which
  every tool will load after the public guidance), and the original files are copied to
  `~/.agents/private/imported/`. Show the proposed `PRIVATE.md` and write it only after they agree.
- **Conflicts with the public guidance** (their instructions say the opposite of `~/.agents/core/guidance/CORE.md`):
  explain each conflict in a sentence. Recommend keeping their version in `PRIVATE.md`, since it is read after the
  public guidance and so takes precedence. Change nothing on disk until they have agreed on every conflict.

Files in `~/.copilot/instructions/` and `AGENTS.override.md` keep loading alongside or instead of ours, so offer to
move their content into `PRIVATE.md` and remove them; leave them if the user prefers.

Once agreed: copy each existing file into `~/.agents/private/imported/` with the tool in its name (for example
`codex-AGENTS.md`), then delete the original guidance files that sync will write. An existing skill folder with one
of our names: move it into `~/.agents/private/imported/skills/`, after saying so.

## 4. Optional short interview

Say that this is optional and any question can be skipped. Ask, one or two at a time:

1. How should the agent address you, and what is your field?
2. Which shell do you use (for example PowerShell 7, Windows PowerShell, zsh)?
3. Do you use Zotero? Through which library or institution do you get journal articles, and do you know its LibKey
   library ID?
4. Your main projects, with their folders.
5. Anything you always want or never want an agent to do.

Fill `~/.agents/core/templates/private/PRIVATE.md` with the answers (merged with anything kept in step 3) and save
it as `~/.agents/private/PRIVATE.md`. Leave skipped items blank. If the user skips everything, still copy the
template there.

## 5. Offer to keep the private layer in git

Offer once: `~/.agents/private` can be a git repository, and a private GitHub repository if they want the same
personal layer on several computers. It must never be public. Declining is fine; do nothing more.

## 6. Run sync

Windows (works under the default script policy without changing it):

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.agents\core\sync.ps1"
```

macOS and Linux:

```bash
bash ~/.agents/core/sync.sh
```

- **Exit code 2:** a guidance file was edited by hand or was not made by sync. Nothing was changed. Show the user
  the file and the message, offer to move the hand edit into `PRIVATE.md`, and run sync again once they agree.
- **Windows blocks the script anyway** (organization policy, or PowerShell's restricted language mode): do not
  change any setting. Do what `sync.ps1` does by hand, step by step: write each tool's guidance file (the public
  guidance, then `PRIVATE.md`, then the computer's file in `~/.agents/private/machines/` if any, joined with blank
  lines; for Claude Code, a `CLAUDE.md` holding `@` import lines for those files instead), and create a directory
  junction (`New-Item -ItemType Junction`) for each skill in `~/.agents/skills` and in each chosen tool's skills
  folder. Tell the user that sync could not run, so these files must be refreshed the same way after each update.
- **Size warning:** tell the user; their `PRIVATE.md` is probably long enough to crowd out project instructions
  in Codex.

## 7. Report, and check it loaded

Report in plain language what sync printed: which tools now load the guidance and which skills are linked. On an
update, show the `CHANGELOG.md` entries newer than the version sync said it updated from.

Then ask the user to open a **new** chat in each tool and ask: "Which personal guidance and skills did you load?"
The answer should mention working with a scientist and list the six skills. For Copilot in VS Code, the chat's
session target must say **Copilot**, not Local. If a tool doesn't see them, check the troubleshooting section of
the README.

## Removing it

Run sync with `-Uninstall` (Windows) or `--uninstall` (macOS and Linux) first, while it still exists. It removes the
links and the files it generated and leaves anything edited by hand. Offer to copy the user's earlier files back
from `~/.agents/private/imported/`. Then delete `~/.agents/core`. Leave `~/.agents/private` unless the user asks.
