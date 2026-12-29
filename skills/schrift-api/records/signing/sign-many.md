# Sign many documents at once

**Asks like:** підписати всі документи одразу, массовое подписание, підписав пачку а частина не підписалась, чому не всі документи підписані, одним ключем 30 актів
**In short:** You tick documents and sign them in one pass. Nothing checks that you opened them, and some ticked documents are left out, so compare the count afterwards.
**Not this:** one document -> `sign-document.md`; everyone signs a copy -> `group-signing.md`.

## Where
- Document list -> icon "Масове підписання" -> tick documents, or "Вибрати все".
- API: look for the operation in the OpenAPI file (one signature per request).

## Who can
- The performer of the rows, with the right to sign. It works for one position at a time.

## Before you start
- With nothing waiting you see "Немає документів для підписання на основі поточних фільтрів".
- Fields of a Word file reach the file only after "Зберегти поля", and the saved file is what gets signed: fill and save them first.
- Open and read what you are going to sign.

## Already filled in
- "Вибрати все" takes the documents loaded in the list, not necessarily all that match: scroll and check the number.

## Steps
1. Press the icon and tick the documents.
2. Press "Підписати" (or "Відмовити" with one common reason).
3. Choose the simple signature or a key and confirm: once for all, except cloud keys (Limits).
4. After the pass, check which documents still wait.

## What it does not do
- Does not ask you to view the files.
- Documents where the selected position has no row ready to sign are skipped; a warning that stays until closed says "Для вибраної посади немає доступного рядка підпису. Пропущено документів" with their number and list.
- Documents that the chosen signature or key cannot sign (they need КЕП/УЕП, a seal key, a protected device or another algorithm) are skipped and listed with the reason.

## What happens by itself and to others
- Each document is signed separately; its senders and next stages react as with a single signature.
- When you have both signature and seal rows, signatures go first, then seals.
- **Cannot be undone:** the mass "Відмовити" shows no warning about exchange, and for a Вчасно document, or one received through ПТАХ, the refusal is final for the other side (`refuse-to-sign.md`).
- With a key file a failed document can stop the pass: "Відновити" goes on with the remaining documents and does **not** retry the failed one. Otherwise one failure does not stop the rest.

## Limits
- Cloud keys: with ПриватБанк SmartID and Вчасно.КЕП every document asks for its own confirmation in the app. With Дія.Підпис or АЦСК Україна a mass pass does not work: sign one document at a time. If any ticked row is a "Печатка" row, cloud keys are closed for the whole set.
- A Вчасно document is signed in the pass only in the CAdES detached format; with another format it is skipped with a message and is signed separately.

## Undo
- No bulk undo: cancel each signature (`cancel-own-signature.md`).

## Related
- usually next: `row-states-and-errors.md` - a row that stayed unsigned
- see `cloud-key.md`
