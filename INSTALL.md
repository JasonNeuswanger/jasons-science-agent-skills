# Install and update procedure (for the agent)

You are an AI agent installing or updating these skills on the user's computer because the user pasted the
install block from the README. Follow these steps in order.

**Ground rules**

- Before each command, say in one plain sentence what it does.
- **Run the commands below exactly as written** rather than writing your own. They work in Windows PowerShell 5.1,
  PowerShell 7, bash and zsh. If you must write PowerShell yourself, never assign to PowerShell's built-in
  variables, which are read-only or reserved and are not case-sensitive: `$home`/`$HOME`, `$pwd`, `$host`, `$input`,
  `$args`, `$error`, `$matches`, `$profile`, `$_`. Use names like `$userHome` instead.
- Never change system or security settings, including PowerShell's execution policy, to get past a failure: stop
  and tell the user what failed.
- Never print the contents of files that may hold passwords or keys.
- **Ask the user once, in step 2,** for approval of every change outside `~/.agents/core`. After they approve, carry
  out steps 3 to 5 without asking again, except to put the optional interview questions.

Paths use `~` for the home folder. On Windows that is `$env:USERPROFILE`, not `$HOME` (which some managed computers
point at a network drive). `~/.agents/core` is this repository; `~/.agents/private` is the user's own layer.

## 1. Check what is here (read-only)

First make sure `INSTALL.md` sits directly in `~/.agents/core`. If you unpacked a zip file, GitHub puts everything
inside one extra folder (`jasons-science-agent-skills-main`); move its contents up into `~/.agents/core` and remove
the empty folder. Then run the check, which changes nothing:

Windows:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.agents\core\sync.ps1" -Check
```

macOS and Linux:

```bash
bash ~/.agents/core/sync.sh --check
```

It reports the system, whether this is a first install or an update, which agent tools it can see, the state of
each existing instruction file, and any existing skill folders with the same names as ours.

- **Update:** if it says `UPDATE`, skip to step 6.
- **First install:** continue with step 2, even if `~/.agents/core` was already there from an earlier attempt that
  stopped partway.
- **Earlier setup:** if the check says `~/.agents` is itself a git repository, it holds an earlier personal
  setup, and this install nests inside it. Treat this as a first install, and add to the step 2 proposal: update
  it (`git -C ~/.agents pull`), then make it the private layer by renaming `~/.agents` to `~/.agents-moving`,
  creating `~/.agents`, and moving `~/.agents-moving/core` to `~/.agents/core` and `~/.agents-moving` to
  `~/.agents/private`. Run the check again afterwards. If the moved folder has a `PRIVATE.md`, it is already a
  private layer for these skills: keep its `PRIVATE.md` and `tools.txt`, follow any migration notes in its
  `README.md`, and skip the interview. Instruction files or skill folders that are links into the old setup are
  removed in step 3, not copied.
- **The check itself is blocked** by the computer's script policy: say so, then gather the same facts with
  individual read-only commands (which policy allows), and continue.

Downloading without git, in Windows PowerShell 5.1 (also works in 7):

```powershell
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12
Invoke-WebRequest -UseBasicParsing -Uri https://github.com/JasonNeuswanger/jasons-science-agent-skills/archive/refs/heads/main.zip -OutFile "$env:TEMP\agent-skills.zip"
Expand-Archive -Path "$env:TEMP\agent-skills.zip" -DestinationPath "$env:TEMP\agent-skills" -Force
```

On an update without git, replace `~/.agents/core` completely with the new copy (delete it, then move the new one
in), so skills removed upstream disappear.

## 2. Assess, propose, and ask once

Read each existing instruction file the check reported as `foreign` or `edited`, and any `codex override` or
`copilot extra instructions` it listed. Then put **one message** to the user that covers all of this, in plain
language, and ask for approval:

1. **Which tools to set up.** Suggest the ones the check found: **copilot** (GitHub Copilot in VS Code, the Copilot
   app or command line), **claude** (Claude Code), **codex** (OpenAI Codex), **posit** (Posit Assistant in
   Positron), **gemini** (Gemini CLI), **antigravity** (Google Antigravity). They can add or remove any.
2. **What happens to their existing instructions**, one of:
   - **Nothing of substance** (missing, empty, or only defaults): the files will be replaced, with copies kept in
     `~/.agents/private/imported/`.
   - **Content worth keeping:** recommend "keep both": their text goes into `~/.agents/private/PRIVATE.md`, which
     every tool loads after the public guidance, and the originals are copied to `~/.agents/private/imported/`.
   - **Conflicts with the public guidance** (their instructions say the opposite of
     `~/.agents/core/guidance/CORE.md`): explain each conflict in a sentence and recommend keeping their version in
     `PRIVATE.md`, which is read after the public guidance and so takes precedence. If they want to settle
     conflicts differently, agree on each before going on.
   - A Codex `AGENTS.override.md` or files in `~/.copilot/instructions/` keep loading alongside or instead of ours:
     propose moving their content into `PRIVATE.md` and removing them, or leaving them if the user prefers.
   - Existing skill folders with our names: propose moving them to `~/.agents/private/imported/skills/`.
3. **The folders that will be created or changed:** `~/.agents/private/`, `~/.agents/skills/`, and for each chosen
   tool its guidance file and skills folder (`~/.claude/CLAUDE.md` and `~/.claude/skills/`; `~/.codex/AGENTS.md`;
   `~/.copilot/copilot-instructions.md` and `~/.copilot/skills/`; `~/.posit/assistant/AGENTS.md`;
   `~/.gemini/GEMINI.md`; `~/.gemini/config/GEMINI.md` and `~/.gemini/config/skills.json`).
4. **An optional short interview** (step 4) to start their private guidance, which they can skip entirely.

When they approve, do steps 3 to 5 and then step 7 without further approval requests.

## 3. Set up the private layer and move existing files

- Create `~/.agents/private/`. Write the chosen tools to `~/.agents/private/tools.txt`, one name per line,
  starting from `~/.agents/core/templates/private/tools.txt`.
- Copy each existing guidance file into `~/.agents/private/imported/` with the tool in its name (for example
  `codex-AGENTS.md`), then delete the original, since sync will write it. A guidance file that is a link into an
  earlier setup in `~/.agents` is only removed. So are links in `~/.claude/skills`, `~/.codex/skills` and
  `~/.copilot/skills` that point into that earlier setup.
- Move existing same-named skill folders into `~/.agents/private/imported/skills/`.
- Carry out whatever was agreed for override and extra instruction files.

## 4. Optional short interview

Say again that this is optional and any question can be skipped. Ask one or two at a time:

1. How should the agent address you, and what is your field?
2. Which shell do you use? The check in step 1 already shows the likely answer; offer the usual options for
   their system:
   - Windows: Windows PowerShell (built in), PowerShell 7 (if installed), or Git Bash.
   - macOS: zsh (the default since 2019) or bash.
   - Linux: bash (most common) or zsh.
3. Do you use Zotero? Through which library or institution do you get journal articles, and do you know its LibKey
   library ID?
4. Your main projects, with their folders.

Fill `~/.agents/core/templates/private/PRIVATE.md` with the answers (merged with anything kept in step 2) and save
it as `~/.agents/private/PRIVATE.md`. Leave skipped items blank. If the user skips everything, still copy the
template there.

Then offer once: `~/.agents/private` can be a git repository, and a private GitHub repository if they want the same
personal layer on several computers. It must never be public. Declining is fine.

## 5. Run sync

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
  folder. For Antigravity, write `~/.gemini/config/GEMINI.md` with `@[label](path)` include lines for those files
  and a `~/.gemini/config/skills.json` whose `entries` list the full paths of `~/.agents/core/skills` and
  `~/.agents/private/skills`. Tell the user that sync could not run, so these files must be refreshed the same
  way after each update.
- **Size warning:** tell the user; their `PRIVATE.md` is probably long enough to crowd out project instructions
  in Codex.

Then go to step 7.

## 6. Update (when step 1 said UPDATE)

Run sync as in step 5. No approval step is needed, since nothing outside the installed folders changes; exit
code 2 is handled as in step 5.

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
