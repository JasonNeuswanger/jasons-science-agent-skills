# Change log

Substantive changes, newest first. Each version number matches the `VERSION` file.

## 0.2.0 (2026-12-04)

Gemini CLI and Google Antigravity can be chosen as tools. Gemini CLI gets the combined guidance in
`~/.gemini/GEMINI.md` and finds the skills in `~/.agents/skills` itself. Antigravity gets a rules file in
`~/.gemini/config/` that includes the guidance files directly, and a `skills.json` listing the skill folders,
because it does not follow links.

The install now recognizes an earlier setup kept directly in `~/.agents` (a git repository there) and moves it
into the private layer, and sync replaces broken skill links left by such a setup.

## 0.1.1 (2026-12-04)

Install made sturdier for any model: a read-only check (`sync.ps1 -Check`, `sync.sh --check`) replaces
commands the agent used to improvise, the install asks for approval once instead of at several steps, and a
leftover copy from an interrupted install is treated as a first install.

## 0.1.0 (2026-12-04)

First release: general guidance for working with a scientist; skills `write-technical-prose`,
`write-how-to-guides`, `library-to-zotero`, `zotero-reference-standards`, `consult-external-models` and
`handle-secrets`; install and update for GitHub Copilot, Claude Code, Codex and Posit Assistant on
Windows, macOS and Linux.
