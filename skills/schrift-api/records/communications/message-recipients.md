# Who receives a message

**Asks like:** кому піде моє повідомлення, щоб не побачили всі, як написати лише одній людині, сообщение увидел клиент, чому робоча група вже в одержувачах, "Одержувач невірний", "У Вас немає доступу до цієї події"
**In short:** Visibility of a message is set by the recipient field. The most costly slip: leaving recipients hidden and expecting it to reach one person.
**Not this:** whether they get a signal -> `notify-or-silent.md`; reusable list -> `recipient-groups.md`; chat participants -> `chats.md`.

## Where
- The message panel: the icons "Вибрати одержувачів" and "Приховати одержувачів і перейти до відправлення всім", the field "Одержувачі".
- Company default: "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування" -> "Пропонувати доступ робочій групі до нової події".
- API: `Targets` in `SendDocumentMessage`, `SendTaskMessage`, `SendEventMessage`.

## Who can
Choosing recipients: the author. The company default: the change right "Загальні налаштування", by default only the owner. Outside contacts need the right of your position to communicate outside the company.

## Before you start
Check whether outside contacts have access to the object: with its bell on "Робоча група" reaches them too; with the bell off it does not open the message to them.

## Already filled in
Recipients are hidden. In cards the browser remembers your last choice; in "Комунікації" the panel always starts hidden. With the company default on, "Робоча група" is already in the field, without the bell (in "Комунікації" with it).

## Steps
1. Press "Вибрати одержувачів".
2. Remove "Робоча група" if only some should see it.
3. Pick employees, contacts, counterparties, departments, companies or groups.
4. Send.

## What it does not do
- A personal chat of two shows no recipient choice: everything goes to the other person, nobody can be added; create another chat for a third.
- The company default does not affect replies and quotes: they start with the recipients of the original message, "Робоча група" included if it was open to the group -> `write-message.md`.

## What happens by itself and to others
- **Sends a message:** hidden recipients mean the whole working group, outside contacts included, is notified. Where "Обмін інформацією без обмежень" is off, only those your position may inform.
- **Opens access:** a colleague from outside the group gets access to all events and files open to it.
- **Sends a message:** a contact without a Schrift account is e-mailed a link to the object if an e-mail address is on the card; a guest link deactivated earlier works again when a new message is shared with them.
- An empty field makes a note only your position sees (so also its acting person, referent or a later holder).
- "Робоча група" is open to its present and future members among employees; an outside contact added later does not see earlier messages by itself, open access to them.
- A message scheduled for later reaches nobody until its time, and "Робоча група" then means its members at that moment -> `write-message.md`.
- A new e-mail address typed in the field creates a contact.

## Limits
- Confirmation from 5 people, see `write-message.md`.
- "Одержувач невірний": nobody to send to. For a letter: no recipient has an e-mail address, for example when a draft is sent from its menu; open it and add the address.
- "У Вас немає доступу до цієї події": the message is deleted or not open to the position you act from, even if the document is. Act from the position that received it, or ask the author to open it.

## Undo
Delete the message within the term, or close one person's access to it in its details. A member of "Робоча група" still sees a message open to the group: first press "Залишити доступ лише учасникам події" in its details (then only the named participants see it). What they read stays read.

## Related
- `notify-or-silent.md`
- `change-or-delete-message.md`
