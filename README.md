# Science agent skills

Guidance and skills that make an AI coding agent work the way a careful scientist would want: it matches claims to
the evidence, never guesses units or conventions, sizes its work to what you asked for, and keeps passwords and API
keys out of chats and files. It works with GitHub Copilot, Claude Code, Codex and Posit Assistant, on Windows,
macOS and Linux. Everything here is free to use, change and share (CC0).

This is for GitHub Copilot in VS Code (and the other coding agents above), not the Microsoft Copilot app built into
Windows.

## Install or update

1. Open a **new** chat in a mode that can run commands. In VS Code's Copilot Chat, choose **Agent**, and check that
   the session target says **Copilot**, not Local.
2. Paste the block below and send it. Expect to approve 15 to 25 commands. The agent explains each one first and
   asks before changing any file you already have.
3. When it finishes, open another new chat and ask "Which personal guidance and skills did you load?"

Run the same block later to update.

```text
Install or update the science agent skills from
https://github.com/JasonNeuswanger/jasons-science-agent-skills on this computer.

1. The target is the folder .agents/core inside my home folder, not the current workspace. If it is a git
   clone, update it with git pull. If it doesn't exist, clone the repository there, or, if git isn't installed,
   download the repository's zip file and unpack it so that INSTALL.md sits directly in .agents/core.
2. Read .agents/core/INSTALL.md in my home folder and follow it step by step.

Explain each step in plain language before you run it. Don't change or delete any of my files outside
.agents/core until I agree. If a step fails, stop and tell me what failed; never change system or security
settings to get past it.
```

## What you get

**General guidance** ([guidance/CORE.md](guidance/CORE.md)), loaded in every chat: how to report results, when to
ask and when to decide, how to treat evidence and uncertainty, how to keep changes the size you asked for, and how
to keep your folders free of stray copies and leftovers.

**Skills**, each loaded when a task calls for it:

| Skill | What it does | A request that uses it |
|---|---|---|
| [write-technical-prose](skills/write-technical-prose/SKILL.md) | Writes and revises reports, READMEs, manuscripts and emails so claims match the evidence and the text doesn't read as machine-made | "Draft a results summary of this analysis for my supervisor." |
| [write-how-to-guides](skills/write-how-to-guides/SKILL.md) | Writes step-by-step instructions, tutorials and setup guides | "Write a page explaining how to run this model." |
| [library-to-zotero](skills/library-to-zotero/SKILL.md) | Finds the PDF of an article through your library or public archives, checks it is the right paper, and attaches it in Zotero | "Get the PDFs for these five references into my Zotero library." |
| [zotero-reference-standards](skills/zotero-reference-standards/SKILL.md) | Keeps Zotero records consistent: capitalization, author and journal names, item types, duplicates | "Clean up the titles and duplicates in my redd-survey collection." |
| [consult-external-models](skills/consult-external-models/SKILL.md) | Prepares a brief for a second opinion from another AI model and checks what comes back | "Get a second opinion on this model design from another AI." |
| [handle-secrets](skills/handle-secrets/SKILL.md) | Stores API keys and passwords in your computer's own secure storage, and reads them in code without the agent seeing them | "My script needs a Zotero API key. Set that up safely." |

## Your private layer

Your own preferences, computers, projects and accounts go in `.agents/private` in your home folder, never in this
repository. The install starts it for you, from your existing instructions and an optional short interview. To add
to it later, tell your agent in your own words, for example: "Add to my private agent guidance that I
work in R and want commands for whatever shell I'm using." To add your own details to
a skill, such as your library's access routes, put them in `.agents/private/overlays/<skill name>.md`. If you want
the same private layer on several computers, keep it in a private GitHub repository.

## Storing passwords and API keys

You run one command in your own terminal to store a value under a name, and code reads it by that name. The agent
never sees the value, and you never paste it into a chat. The [handle-secrets](skills/handle-secrets/SKILL.md)
skill gives the commands for Windows, macOS and Linux.

## If something doesn't work

**Copilot ignores the guidance.**
1. In the chat, check that the session target says **Copilot**. The older Local setting ignores these files.
2. Start a new chat; guidance loads when a chat starts.
3. If it still doesn't load, your organization's Copilot settings may block personal instructions. Ask your IT
   staff.

**A red error about running scripts.** Windows blocks downloaded scripts by default. The install uses a command
that runs the sync script without changing that setting. Don't change the setting yourself; if the error persists,
the agent can do the same steps by hand (see [INSTALL.md](INSTALL.md)).

**Git isn't installed.** The install downloads the repository as a zip file instead, and updates download it again.

**The agent says it can't run commands.** It is in a chat-only mode (Copilot's Ask mode) or a web chat. Switch to
Agent mode, or follow the manual steps below.

<details>
<summary>Manual install</summary>

1. Download this repository (green **Code** button, **Download ZIP**) and unpack it so that `INSTALL.md` is at
   `.agents/core/INSTALL.md` in your home folder.
2. Create `.agents/private` in your home folder. Copy `templates/private/PRIVATE.md` and
   `templates/private/tools.txt` into it, fill in `PRIVATE.md`, and list your tools in `tools.txt`.
3. Move any existing instruction files listed in step 3 of [INSTALL.md](INSTALL.md) into `.agents/private/imported`,
   and copy what you want to keep into `PRIVATE.md`.
4. Run sync. On Windows, in PowerShell:
   `powershell -NoProfile -ExecutionPolicy Bypass -File "$env:USERPROFILE\.agents\core\sync.ps1"`.
   On macOS or Linux, in Terminal: `bash ~/.agents/core/sync.sh`.

</details>

## Claude.ai and other chat-only apps

Chat apps without access to your files don't read the general guidance. You can still upload the writing skills
and `zotero-reference-standards` as zip files in the app's settings. The other
skills need a computer to act on.

## Removing it

Ask your agent to "uninstall the science agent skills following INSTALL.md". It runs sync's uninstall, which
removes the links and generated files and offers to restore your earlier instructions, then deletes `.agents/core`.
Your private folder stays.

## License

[CC0 1.0](LICENSE): no rights reserved.
