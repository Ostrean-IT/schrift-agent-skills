# Changelog

## 1.4.2 - 2026-12-17

The goal behind the question, the point in bold, only what was checked.

- "How to answer": about 600 characters, no more than 900 unless the person asked for detail; each thought or option is its point in bold on one line with its detail on its own line under it (a nested list item), never on the same line, and bold is the whole point or nothing - never the first words of a plain sentence; before sending, a draft over 900 characters is cut to the answer, the options and the question; in plain text the point is the first sentence of a paragraph. Without a working key the first sentence says the agent cannot see the company's data.
- "Check before you state": a fact about the company's own data or setup only after reading it; "Schrift cannot ..." only after searching the help center and the API documentation.
- "How do I..." questions: the agent names the goal behind a short question and offers the Schrift capabilities that serve it, with how each is switched on. New `references/goals.md` maps eleven common goals (late signing, overview for a manager, a mandatory approver, an outside signer, another system, autofill, incoming documents, a long absence, a vanished document, loading lists, notifications) to capabilities, each with its help center article; checked by the product owner (who opens company settings and creates automation rules, how to nudge a signer, no specific accounting product named).
- What the skill already states - a template address, sheet names, field names - the agent gives itself and never asks the person to send.

## 1.4.1 - 2026-12-17

Shorter answers, no choosing for the person, no writes without agreement.

- New "How to answer" in `SKILL.md`: the answer in the first sentence, never a question back first; about 450 characters, details on request; the person's words, a new term explained once; at a fork one question with lettered options and a recommendation; an ambiguous request restated in one line; no promise of a mechanism not found in the help center, the API documentation or API answers - "I am not sure - I will check".
- Safety rules: nothing is written unless the person asked for that exact write or said yes to its preview; a question is not a request, and a yes to one write does not cover another.
- "How do I..." questions: instead of the web app first and the API second, the agent looks for the ways it can be done - by hand in the web app, from a file, by Schrift itself (a template, a route, a rule), by the agent through the API, by the company's IT through the API or a webhook, by a ready exchange - and offers the two or three that fit, one line each, with a recommendation; details for the way the person picks.
- The agent leads: after an answer it names the next decision people usually face - who, when, the old data, how to check - with two or three options and a recommendation, instead of an open "anything else?"; one decision at a time, or two or three related ones together as one combined solution the person can take with one word.
- The skill's description says that without a working key the agent sees none of the company's data and only explains.
- The help center is read through its table of contents `llms.txt`; an article's `.md` address returns Markdown.
- Messages: only the addressees get 25; a named person who should see the message without a notification gets their own target with 50. The work group (50 with `TargetType` 32) is added by default, as the web app does under the company setting "Suggest workgroup access when creating an event", and is named in the preview; the person can leave it out for one message (personal, confidential) or as their way of working. The agent warns that followers and members with notifications on still get one, and if nobody else may be notified offers to send without the work group. `SendMessage` drops any `AccessType` other than 25 and 50.
- Loading dictionaries from Excel: sheet names match regardless of letter case; a sheet with another name is skipped with a warning in the web app, and a file with no recognized sheet is refused with an error.
- Messages and notes: a text over 1500 visible characters or 20 lines is refused with `MessageTooLong` - the full text goes into an attached file.

## 1.4.0 - 2026-12-16

Answers "how do I..." as a consultant of the web app, also without an API key.

- New "Questions about how to do something" in `SKILL.md`: the agent runs `status` before offering work with the company's data and, without a key, says at once that it cannot see the data, what it can explain and that a key is needed; it develops a short question itself instead of handing the search back; it searches the help center by its site instead of walking the table of contents; it answers with the web app way first and the API second; "Schrift has no ..." or "only through ..." only after searching the help center and the API documentation.
- Loading dictionaries from Excel: "Upload from file" is `ImportDictionaries` as a table - the template address, the exact English sheet names (a sheet with another name is skipped without a message), field names as in the API; the nomenclature has its own import.
- The skill's description also covers questions on how to do something in Schrift.

## 1.3.1 - 2026-12-15

- Audience of a file linked to several events: an event's `Accesses` also lists participants whose access was closed later and does not mark it, so the people found through those events are who the file was opened to, not who sees it now. The agent says the real audience may be wider or narrower, never confirms or denies on that list alone that one particular person sees the file, and when the audience matters offers to share a new copy only with the intended people (`SKILL.md`, "Files" in `references/endpoints.md`).

## 1.3.0 - 2026-12-07

Asks where it matters, follows changes without polling, knows which limit ran out.

- Writes: every write is still shown first, but an explicit yes is needed only for a write that touches more than one object, cannot be undone, notifies people, or goes beyond the user's words. A single write the user asked for, on one object, that notifies nobody and can be undone, follows the preview.
- New "Irreversible operations": before deleting what has no restore (a task with its events, a file version, a dictionary entry, a document already in the trash), merging, blocking, signing or any message people will see, the agent names the consequences and asks, even when the user asked for it. Advice to delete a rule, step, action or template in the web app mentions turning it off as the way back.
- New "Changes and limits": the change feed `External/Documents/Changes` with `OldMaxChangeId` / `NewMaxChangeId` instead of re-reading lists; webhooks of the key for integrations that must react at once; on `RATE_LIMITED` wait `Retry-After` once for a per-minute limit, stop and tell the user for a daily one.
- `RATE_LIMITED` now names the exhausted limit (`Limit: ExternalApiRequestsPerDay` and so on) next to `Retry-After`.
- After attaching a file with `IsFileShared: true` the agent names the work group the file is open to and checks it there: the task's (`Tasks/<TaskId>/Accesses`) for a file added in a task, the document's (`<DocumentId>/Accesses`) for a file of the document itself. A file that was there before may also be linked to other events (`LinkingFileId`) and open to more people: the agent looks for those events and says so when the exact audience cannot be established.
- `references/endpoints.md`: the work-group routes of documents and tasks, the change feed fields and the webhook routes. The signing secret of a webhook, the first one and a rotated one, is saved to a file and never shown in the chat.
- New empty section "Lessons from practice" for checked lessons from real cases.

## 1.2.0 - 2026-11-28

How the agent works with a company, not only how it calls the API.

- New section "Working with the company" in `SKILL.md`: seven steps before proposing a change (what the person wants, how the company does it now, limits, the existing Schrift way, one deciding question, 2-3 working options with their cost including "leave it as it is", new mechanisms last) and a self-check before answering.
- "Prepare - approve - roll back": before a write the agent shows how many objects it touches and how to undo it, or says that it cannot be undone.
- Checks at the moment of a change: count before mass writes, before turning an automation rule off, before conditions "not equal", empty condition groups, dependent value filters and blocking rules; vacant positions; read back after every write; a request "by best practice" does not permit renaming what works. API writes run the company's automation rules.
- New reference `references/best-practices.md`: common document-management practices (contracts, incoming, HR, procurement, assignments, powers of attorney, memos, archive) in Schrift concepts, each with when not to use it and what to ask. A question about the mechanics of rules, functions or fields goes to the API documentation first.
- Notifications: `"IsNotify": false` does not silence anyone - it only skips the due-date reminder. Roles 25 and 30 notify, 50 gives silent access; files are shared silently (`AccessType` 50) with the audience the user names - one position (`TargetType` 20) or the work group (`TargetType` 32, whose followers still get the event) - instead of role 30; when the user does not say who, the agent asks.
- After attaching a file the agent checks who sees that file itself: its `FileAccesses` when it has its own access list, the document's `Accesses` when `IsFileShared` is true; a wider audience than requested is reported.
- After a trial write the agent waits for the result of background automation (plan items, tasks) before asking about the rest.
- Best-practice pointers state API limits: a group executor of `CreateTask` makes a task for each member and alternative execution is not created through the API; `AddDocumentLink` makes no hierarchy and passes no access; a counterparty as a party is found by `PartyAgentId`, not `AgentId`. `references/endpoints.md` maps every operation name the pointers use to its method and route.

## 1.1.0 - 2026-11-25

The position comes from the key: no more looking it up by hand.

- `login` reads the key's own employee and position from `External/Dictionaries/Assignments/Current`, shows them and saves the position with the login. A key whose assignment is not active is refused (new exit code 13, `ASSIGNMENT_INACTIVE`) and the previous login stays.
- A write with `"CurrentPositionId": 0` and no configured position takes the key's own position: saved at login, or read just before the write and then saved for a saved login (a login from 1.0.0 needs no new `login`); a key only from the environment reads it on each such write. The script still always sends a concrete id, never 0; `--dry-run` sends no request at all.
- Changes of the settings file (`login`, `logout`, `set-position`, the saved key position) wait for each other through an OS lock on `config.json.lock` (it stays next to the settings and holds only a random logout marker, no secret) and never overwrite a login that was changed, saved again or removed meanwhile (`CONFIG_CONFLICT` for `login` and `set-position`). Each `login` stores a random `login_id`.
- A `422` is read as "not an assignment key" only by its exact `errorLabel` `Exceptions.RecordWasNotFound`.
- `SCHRIFT_POSITION_ID` and `set-position` still take precedence. A key's own position applies only to that key; a new key at `login` no longer inherits the old key's positions.
- `status` shows the key's employee, position and whether the assignment is active, and warns when the configured position is not the key's.
- `set-position` works with keys that cannot read the employee directory (no Organizations read permission) and warns when the id is not the key's position.
- `POSITION_NOT_CONFIGURED` now means the server cannot tell the key's position (older Schrift, or not an assignment key).

## 1.0.0 - 2026-11-07

First public version.

- `schrift-api` skill in the Agent Skills format for Claude Code, Codex, Cursor and GitHub Copilot.
- `schrift.py`: `status`, `login`, `logout`, `set-position`, `get` / `post` / `put` / `patch` / `delete`, `upload`, `download`; Python 3.9+, standard library only.
- The key is read from `SCHRIFT_API_KEY` + `SCHRIFT_BASE_URL` or from the file saved by `login`, readable only by the user, and is sent only to the address it was saved with.
- Writes that need a position are refused until one is configured.
- Stable error codes and exit codes with a next step for every error.
- Install with `npx skills add` or the Claude Code plugin marketplace.
