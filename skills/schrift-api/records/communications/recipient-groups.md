# Keep a list of recipients: groups and mailing templates

**Asks like:** створити групу одержувачів, зберегти список для розсилки, шаблон рассылки, щоб не набирати щоразу тих самих людей, чому колеги не бачать мою групу, "Групу посад … деактивовано"
**In short:** A group is one name for many recipients; a mailing template is a ready set of rows. The most costly slip: a group saved as "Приватний" is not offered to colleagues.
**Not this:** writing once to several people -> `message-recipients.md`; a chat with fixed members -> `chats.md`; company departments are not edited here.

## Where
- "Адміністрування" -> "Група одержувачів"; or in a recipient field the filter "Групи одержувачів" -> button "Група одержувачів".
- Templates: "+" of "Розсилка та резолюції" -> "Зберегти поточний список як шаблон" or "Вибрати з існуючих".
- API: `ListSendGroups`, `GetSendGroup`, `CreateSendGroup`, `UpdateSendGroup`, `DeleteSendGroup`, `CreateDocumentPlanItemsBySendGroup`.

## Who can
Creating and changing any group, "Приватний" or "Загальнодоступний", needs the change right "Об'єкти - Дії"; without it the group opens read only.

## Before you start
A public group of another person is offered to you only if you may write to all its members.

## Already filled in
From a recipient field the window opens with "Приватний"; from the list it shows "Загальнодоступний", but if you do not touch it the group is saved private.

## Steps
1. Create the group, name it, add recipients.
2. Choose "Приватний" or "Загальнодоступний" deliberately.
3. Save, reopen and check the access type.
4. Use the group as a recipient in a message, access window or distribution.

## What it does not do
- "Приватний" is not secrecy or protection: the list shows all groups, and any employee with the right "Об'єкти - Дії", not only the author, can open and change them.
- A template sends nothing before the document is registered.

## What happens by itself and to others
- **Sends a message:** members are taken at the moment of sending; in a signing row, when the group is chosen.
- An employee in a group is their position: after a change of holder the new holder receives, not the one who left.
- Messages already sent do not change: a new member gets no old ones, a removed one keeps access.
- Changing a public template changes it for everyone; rows already added stay.
- "Архівувати" hides the group from choosing; templates and automation rules that name it start to fail ("Групу посад … деактивовано"), so replace it there first, or restore the group from "Архів".

## Limits
none

## Undo
Archived groups are restored from the "Архів" view.

## Related
- `message-recipients.md`
- mailing rows of a document belong to its distribution block
