# See who has access and switch between view and edit

**Asks like:** хто бачить документ, заборонити редагувати, только чтение для сотрудника, почему все могут менять договор, кто видит черновик
**In short:** While the company setting "Вільна постановка задач" is on (the default), a colleague cannot be limited to viewing; only an outside contact can.
**Not this:** add a person -> `open-access.md`; remove one -> `close-access.md`; change who owns it -> `change-owner.md`; who may sign -> the signature rows.

## Where
- The card -> the participants counter -> "Налаштування доступу": the list; in each row "Може переглядати" or "Може редагувати".
- The gear there: "Право редагування за замовчуванням" and "У зовнішніх контактів".
- API: `ListDocumentAccesses`, `UpdateDocumentEditingShared`.

## Who can
Anyone with access sees the list. Rights are changed by the owner or a position that may give tasks to the owner; not for a closed, rejected or deleted object or one that came from a partner company ("Зміна доступів не підтримується в цьому стані об'єкта"). In a task they are changed only when it is for execution, by its executor or whoever may give them tasks; for signing, approval, review and other tasks Schrift sets access itself ("Редагування вимкнено. Доступ до задач керується автоматично на основі ролей та типів задач").

## Before you start
The owner has "Власник" and full rights. A viewer reads, writes messages and adds files; an editor also changes the subject, the fields and the files to sign.

## Already filled in
The company setting "Право на редагування нового об'єкта системи за замовчуванням" (on by default) decides what new participants get.

## Steps
1. Open the list.
2. For one person choose "Може переглядати" or "Може редагувати" in their row.
3. For everybody added later use "Право редагування за замовчуванням"; in a document or task answer "Застосувати до поточних учасників?": "Лише для нових" or "Застосувати до всіх".
4. "У зовнішніх контактів" decides whether counterparty contacts may edit.

## What it does not do
- The list does not say why a person has access: look for the grounds in "Події", the journal rights and the linked objects.
"Може переглядати" does not stop messages or adding files.

## What happens by itself and to others
- "Застосувати до всіх" overwrites rights set by hand; the author keeps editing. "У зовнішніх контактів" applies at once to contacts already there.
- A draft in a registration journal is also seen by every position with the right to view that journal, before registration.
- Changing the owner withdraws the sent signature requests of the route and the registration task (`change-owner.md`).

## Limits
While free task giving is on, the "Може переглядати" choice for colleagues is not offered. To get it, the company unticks "Вільна постановка задач", which also changes who may give tasks to whom (`../people/who-may-write-and-assign-tasks.md`).

## Undo
Choose the other right. Overwritten individual rights are set again by hand.

## Related
- after: `open-access.md`
- after: `close-access.md`
- instead: `../registration/journal-readers.md` - who sees a journal's documents
