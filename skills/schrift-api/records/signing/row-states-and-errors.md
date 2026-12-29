# States and errors of a signing row

**Asks like:** що означає надіслано, чому не надіслано хоча я відправляв, підпис недійсний що це, у рядку помилка, сплив термін що робити
**In short:** The state shows what the signer is waiting for. "Помилка" on a signature row also switches "Автонаправлення" off, so the following rows wait.
**Not this:** why signatures broke -> `signatures-after-change.md`; an error while signing with a key -> `sign-document.md`.

## Where
Web app: "Процес підписання", the status of each row. API: ListDocumentPlanItems.

## Who can
Anyone who sees the document reads the state; the actions need rights over the route -> `send-for-signing.md`.

## Before you start
none

## Already filled in
none

## Steps
- "Не надіслано" - no task yet, also after a recall, a replaced signer or a cancelled signature. Send the row or switch auto-sending on.
- "Надіслано" - the signer has the task. Wait, write to them, or "Відкликати".
- "Підписаний" - done. On a "Рев'ю" row look for the hint that the document changed since: the mark is then history -> `agree-text-first.md`.
- "Відмовлено в підписанні" - the reason is in the row. Correct and resend, or change the signer in the row. Do not just delete it: without the last unsigned row a document signed by the others goes to registration -> `recall-from-signing.md`.
- "Підпис недійсний" - the signed content changed. Send again; nobody is asked by itself.
- "Помилка" - the system could not send the row by itself; the reason is in the row and the hint. Fix it, then switch "Автонаправлення" on or send the row.
- "Сплив термін" - the date passed unsigned -> `signing-deadline.md`.

## What it does not do
A state does not tell whether the signer opened the document -> `../communications/was-it-read.md`.

## What happens by itself and to others
A signature row with "Помилка" stops the following ones; a failed mailing row leaves "Автонаправлення" on.

## Limits
In the API a cancelled signature reads like a row not signed yet.

## Undo
A saved change of the row or switching auto-sending on clears "Помилка".

## Related
- `auto-sending.md`
- `recall-from-signing.md`
