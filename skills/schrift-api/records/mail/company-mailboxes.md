# Mailboxes for all employees

**Asks like:** підключити пошту всім співробітникам, завантажити пошти списком з Excel, подключить почту всем сразу, налаштувати пошту за працівника
**In short:** An administrator loads a list of mailboxes from an Excel template, or manages the mailbox of one position in its card. The upload does not test passwords or servers, so a wrong one shows up only later.
**Not this:** your own mailbox -> `own-mailbox.md`; a person who left -> `mailbox-of-leaver.md`.

## Where
- "Акаунт компанії" -> "Інтеграції" -> the block "Використання email у Шрифт": "Завантажити файл з даними" and "Завантажити шаблон". The tab is shown only with the right to view "Управління тарифом" (by default the owner and administrators).
- One position: "Організаційна структура" -> the position card -> tab "Інтеграція email".
- API: look for the operation in the OpenAPI file.

## Who can
- The list upload needs the change right "Налаштування інтеграцій".
- In a position card: connecting needs both "Налаштування інтеграцій" and the change right "Організаційна структура та Співробітники"; changing, switching off or removing needs the latter.

## Before you start
Take the template: it needs the position numbers and the columns for address, both servers with ports, password, mode (send and receive, send only, receive only), deleting after import and active. Fill them all; the yes/no columns take yes or no.

## Already filled in
none

## Steps
1. Download the template and fill one row per mailbox.
2. Upload the file.
3. Check the position cards for errors: that is where a wrong password shows.

## What it does not do
- Does not check passwords or servers at upload, even when the screen says success.
- Does not load old letters: only letters that arrive after connecting.

## What happens by itself and to others
- Each mailbox belongs to the position: whoever holds it, its assistants and acting persons use it.
- One invalid cell refuses the whole file; position numbers that are unknown or unavailable are listed and nothing is uploaded.
- The screen can report success although nothing or not everything was saved: an address already used by another position is skipped, of rows with the same address only the first is taken, and if any position would get more than 5 mailboxes the whole file is skipped. Check the position cards.
- A row for an address already connected to the same position overwrites its settings and password; the "active" column does not switch such a mailbox on or off.
- **Cannot be undone:** turning company encryption on erases the mailbox passwords and switches off Schrift addresses; after decrypting, Schrift addresses stay off and connected mailboxes, old or new, are not read even if saved again; saving only releases their waiting outgoing mail. Ask Schrift support (`../company/encryption-add-on.md`).

## Limits
At most 5 own mailboxes per position, switched-off ones counted; the Schrift address is not counted. A row with an address already used by another position is not loaded.

## Undo
In the position card: "Деактивувати" stops import and sending and keeps the settings, "Активувати" brings it back, "Видалити" removes it for good.

## Related
- `own-mailbox.md` - one mailbox, the fields and Gmail
- `mailbox-of-leaver.md` - when somebody leaves
