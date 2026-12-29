# Give a person access to a document

**Asks like:** відкрити доступ колезі, показати договір бухгалтеру, чому він не бачить документ, новий учасник не бачить старі повідомлення, показать документ контрагенту, редагування не можна змінити
**In short:** The added person usually may edit too, not only read, and an outside contact with an e-mail gets a letter with a link even when you add them without notification.
**Not this:** they must sign -> `../signing/add-signer.md`; you want to send it for work after registration -> `send-after-registration.md`; anybody with a link -> `public-access.md`; a link for one outside person -> `guest-link.md`.

## Where
- The card -> the participants counter ("Налаштування доступу") -> "Відкрити доступ" -> window "Надання доступу".
- One event or file: its menu -> "Відкрити доступ".
- API: `OpenDocumentAccess`, `OpenTaskAccess`, `OpenDocumentEventAccess`, `OpenDocumentFileAccess`.

## Who can
Any participant with access whose role allows actions (a read-only role does not). An outside contact or counterparty is added only by a position with the role "Зовнішні комунікації" (the roles "Власник" and "Адміністратор" alone do not give it).

## Before you start
A stricter "Рівень доступу" still hides the document from them (`confidential-documents.md`). A private object (personal chat, notes) refuses new participants. A key "for AI" needs irreversible actions allowed by the company owner to reach outside people.

## Already filled in
A person or position is preset "Зі сповіщенням"; a group (work group, recipient group, company, department) is preset "Без сповіщення". New objects let participants edit unless the company or the owner changed that (`who-has-access.md`).

## Steps
1. Press "Відкрити доступ" and choose people or a group.
2. Choose "Зі сповіщенням" or "Без сповіщення"; add a comment if needed.
3. If linked objects exist, the next step offers them: tick what is needed.
4. If the person must only read, check their row.

## What it does not do
- Gives no task and asks for no signature.
- "Без сповіщення" gives no notice to a colleague.
- **Sends a message:** an outside contact with an e-mail and no Schrift of their own gets the letter with the link even "Без сповіщення".
- Access to one event or file also opens the object, not the other events.

## What happens by itself and to others
- **Opens access:** the person joins the work group and sees events addressed to it, earlier ones too, but not earlier messages addressed to named people.
- In the window of one event, "Відкрити доступ до всіх доступних мені подій" also opens the earlier events you see; with "Робоча група" as the recipient your personal messages become visible to the whole group.
- If everyone chosen already has access and there is no comment: "Вибрані одержувачі вже мають доступ" and nothing is sent.

## Limits
The same people for every such document: a template recipient, a rule, or the journal read right (`who-has-access.md`).

"Редагування не можна змінити для об'єкта, спільного з компанією-партнером": the document, task or file came from a partner company, so "Може переглядати" / "Може редагувати" cannot be changed on your side. Only the company that owns it can: ask them.

## Undo
`close-access.md`. What the person has read or downloaded stays with them.

## Related
- instead: `send-after-registration.md`
- after: `close-access.md`
- instead: `../people/open-position-objects-to-another-position.md` - everything of one position
