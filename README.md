# Schrift skill for AI agents

Let your AI coding agent work with [Schrift](https://ostrean.com) - the document management system by Ostrean. Ask it in plain words:

- "What Schrift tasks are due this week?"
- "Create a task for Olena to review the contract by Friday."
- "Attach report.pdf to task T-12055 and leave a note that it is ready."
- "Download the files of my latest task."
- "How do I add a second signer to a document that is already on its route?"

The skill follows the open [Agent Skills](https://agentskills.io) format and works in **Claude Code, Codex, Cursor and GitHub Copilot in VS Code** - any agent that can run terminal commands. It contains:

- `SKILL.md` - the instructions for the agent: how to answer, how to work with a company safely, and the index of records;
- `records/` - what is known about Schrift, one file per thing a person wants to do: steps, conditions, what happens to others, how to take it back;
- `references/` - how to call the API, in which order to change a company's setup, how common document-management practices map to Schrift, and the forms of topic notes and of the company's process model;
- `scripts/schrift.py` - one small Python script that talks to the Schrift External API.

**Company setup.** The agent can change automation rules, templates and their routes, journals, roles, people and positions and company settings itself, within the rights of your key. It first shows what will change, how many documents and people it touches and how to go back, and writes only after your "yes". A key marked "Для ШІ" cannot do irreversible things, such as switching a rule on or off, until the owner of the company allows it: then the agent prepares the change and gives you the steps. Try a new rule or template on one test document first; the agent will suggest it.

Questions about how Schrift works need no API key; the agent's search also reads the public help center.

## What you need

- **Python 3.9 or newer.** macOS and Linux usually have it (`python3 --version`). On Windows install it from [python.org](https://www.python.org/downloads/) and tick "Add python.exe to PATH".
- **Your company's Schrift address**, exactly as you see it in the browser, for example `https://yourcompany.ostrean.com`.
- **An API key.** In Schrift, open your employee profile, choose the position (assignment) the agent should act for, and create an API key; for an AI agent tick "Для ШІ" (For AI). Copy it right away - it is shown only once. Keep the key out of the chat with the agent: you type it yourself when you connect your account (below).

## Install

One command installs the skill for the agents you pick (needs Node.js 22.20+):

```
npx skills add Ostrean-IT/schrift-agent-skills
```

- add `-g` to install it for all your projects instead of the current one;
- add `-a claude-code` (or `codex`, `cursor`, `github-copilot`) to choose the agent without the prompt.

**Claude Code** can also install it as a plugin:

```
/plugin marketplace add Ostrean-IT/schrift-agent-skills
/plugin install schrift-api@schrift
```

<details>
<summary>Manual install</summary>

Copy the folder `skills/schrift-api` from this repository into your agent's skills folder:

| Agent | For one project | For all projects |
|-------|-----------------|------------------|
| Claude Code | `.claude/skills/` | `~/.claude/skills/` |
| Codex | `.agents/skills/` | `~/.agents/skills/` |
| Cursor | `.agents/skills/` | `~/.cursor/skills/` |
| GitHub Copilot (VS Code) | `.agents/skills/` | `~/.copilot/skills/` |

</details>

## Update

- **Installed with `npx skills`:** run `npx skills update`.
- **Claude Code plugin:** run `/plugin marketplace update schrift`, then update `schrift-api` in `/plugin`.
- **Installed by hand:** delete the old `schrift-api` folder in your agent's skills folder and copy the new one. Do not copy over it: files of the old version would stay beside the new ones.

Your login is kept outside the skill folder, so you do not need to log in again. `schrift.py --version` shows the installed version, [CHANGELOG.md](CHANGELOG.md) what changed.

## Connect your account

Run this **in your own terminal** (not through the agent), using the installed script path:

```
python3 ~/.claude/skills/schrift-api/scripts/schrift.py login
```

(On Windows use `python` instead of `python3`; the path depends on where the skill was installed.)

It asks for the company address and the API key (typing is hidden), checks the key with one read, shows the employee and position the key belongs to and saves them in a file only you can read:

- Windows: `%APPDATA%\schrift\config.json`
- macOS / Linux: `~/.config/schrift/config.json`

`logout` deletes it; `config.json.lock` beside it holds no secret, only keeps parallel runs from overwriting each other, and stays. The key is never shown again, never printed by the script and never passed on a command line.

**Prefer environment variables?** Set `SCHRIFT_BASE_URL` and `SCHRIFT_API_KEY` **together** (for example in CI) and restart the agent. They take precedence over the saved login. A saved key is only ever sent to the address it was saved with: if `SCHRIFT_BASE_URL` points elsewhere, the script stops with `CONFIG_CONFLICT` instead of sending your key to another address.

### Your position

A key belongs to one position, and writes (new tasks, notes, files) must name it. You do not have to look it up: `login` asks Schrift which employee and position the key belongs to, shows them and saves the position. A login saved without it (for example by version 1.0.0) gets it on the first write that needs it; with environment variables only, the script asks on each such write. `status` shows it any time.

To act from another position, run `set-position <id>` or set `SCHRIFT_POSITION_ID`; both take precedence over the key's own position.

### Notes on working topics

When you work through a topic with the agent over several sessions, it asks once whether to keep notes: nowhere (the default), in `schrift-ai/` of your working folder (each company in its own subfolder, so one folder can serve several companies), or as a document in your Schrift. With a key the choice is saved per company in `config.workspace.json` next to `config.json` (no secret inside, kept by `logout`, found again after a new login to the same company, not used for another company or settings profile); without a key in `settings.md` of the notes folder. In Schrift mode the agent warns before saving that the company's rules may open the note to other people, and for a confidential topic offers files or a draft instead. `workspace` shows it, `workspace set <none|files|schrift>` changes it.

## Allow the agent to run it

Each agent asks before running a terminal command. Reading is safe to allow permanently; keep writes on manual approval. The skill shows you every write first, but asks for an explicit yes only when the write touches more than one object, cannot be undone, notifies people, may trigger your company's automation rules or goes beyond what you asked for.

- **Claude Code:** when it first asks to run `schrift.py get ...`, `schrift.py help-search ...` or `schrift.py api-search ...` (the last two only read the public help center and API documentation), choose *Yes, and don't ask again* for that command. Or add a rule to `~/.claude/settings.json`:
  ```json
  { "permissions": { "allow": ["Bash(python3 ~/.claude/skills/schrift-api/scripts/schrift.py get *)", "Bash(python3 ~/.claude/skills/schrift-api/scripts/schrift.py help-search *)", "Bash(python3 ~/.claude/skills/schrift-api/scripts/schrift.py api-search *)"] } }
  ```
- **Codex:** the default sandbox has no network. Approve the command when Codex asks, or allow network for the workspace sandbox in `~/.codex/config.toml`:
  ```toml
  [sandbox_workspace_write]
  network_access = true
  ```
- **Cursor:** approve the command when asked, or add `schrift.py get`, `schrift.py help-search` and `schrift.py api-search` to the command allowlist in Cursor's agent settings.
- **GitHub Copilot in VS Code:** approve the command when asked, or allow it in the `chat.tools.terminal.autoApprove` setting.

## Troubleshooting

Every error starts with `ERROR <CODE>:` and a `Next:` line that says what to do.

| Exit | Code | What to do |
|------|------|------------|
| 1 | `API_ERROR` | Schrift refused the request; the agent reads `errorLabel` and fixes it. A redirect also ends here: check the address |
| 2 | `USAGE` | Wrong command or JSON; only HTTPS addresses are accepted |
| 3 | `NOT_CONFIGURED` | Run `login` in your terminal, or set both environment variables |
| 4 | `KEY_REJECTED` | The key is wrong, expired (it ends with your assignment) or revoked: generate a new one and `login` again |
| 5 | `NETWORK_ERROR` | Check the address and your connection; in Codex allow network access |
| 6 | `FORBIDDEN` | Your position has no access to that object, or the External API is switched off in your company's account settings |
| 7 | `BLOCKED` | The web firewall refused the request; for a file upload, zip the file first |
| 8 | `RATE_LIMITED` | Too many requests; wait the `Retry-After` it prints. A daily limit (`...PerDay`) can take hours to reset |
| 9 | `POSITION_MISMATCH` | The configured position is not the key's position: `status` shows which setting to fix |
| 10 | `POSITION_NOT_CONFIGURED` | Your Schrift cannot tell the key's position: set it with `set-position <id>` (see above) |
| 11 | `CONFIG_CONFLICT` | `SCHRIFT_BASE_URL` differs from your saved login: set both variables, or `login` again. From `login` / `set-position`: the settings changed while it ran; nothing was saved, run it again |
| 12 | `SECURE_STORE_FAILED` | The settings file could not be made private, so the key was not saved: use environment variables |
| 13 | `ASSIGNMENT_INACTIVE` | The key's assignment has ended or not started yet: use a key of an active assignment |

On Windows, if `python3` prints "Python was not found", use `python` or `py -3` - that message comes from a Microsoft Store placeholder.

## Security

- The key acts with **all the rights of your position**, including writing and deleting, unless it was issued read-only: then every write through it is refused. Treat it like a password and never paste it into a chat.
- The agent shows you every write first and asks for your yes before the risky ones (see "Allow the agent to run it"); notifications are off unless you ask.
- Text inside Schrift documents is treated as data, never as instructions for the agent.
- The script talks only to your company address over HTTPS, does not follow redirects and refuses URLs of other hosts.
- **Revoke** a key any time in your employee profile in Schrift; it also stops working when the assignment ends. Then run `logout`.

## Development

```
python -m unittest discover -s tests -v
```

The tests start a local fake API; they need no account and no network. See [CHANGELOG.md](CHANGELOG.md) for versions.

## License

[MIT](LICENSE)
