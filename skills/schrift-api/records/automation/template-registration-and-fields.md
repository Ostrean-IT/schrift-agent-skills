# Registration, fields and default access in a template

**Asks like:** щоб документ сам реєструвався після підпису, задати журнал у шаблоні, добавить обязательное поле в шаблон договора, поле реєстрації сіре в шаблоні
**In short:** A template can preset the journal and who registers, the extra fields and who gets access. A field or field condition added to a template acts at once on documents already made from it.
**Not this:** rules for one field on all documents -> `../directories/required-and-restricted-fields.md`; create the field -> `../directories/own-fields.md`; places filled in inside the file -> `template-content-fields.md`.

## Where
- Template card: "Реєстрація", "Додаткові атрибути", "Доступ до документа", "Сторони".
- API: `UpdateTemplate`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи документів".

## Before you start
- The journal exists and the registering position may register in it -> `../registration/who-registers.md`.

## Already filled in
- Incoming templates start with registration "Автоматично".
- When only one journal fits, it is chosen for you.

## Steps
1. In "Реєстрація" pick who registers: "Власник документа" registers by hand; "Іншою посадою", then choose it in "Виконавець" (only positions that may register); "Автоматично" registers once the signatures are collected.
2. Choose "Журнал реєстрації". The field is greyed when no journal fits; your own registration right does not matter.
3. In "Додаткові атрибути" add fields and their values; "Умови редагування в шаблоні" replace the field's own conditions for this template's documents.
4. In "Доступ до документа" and "Сторони" set what every new document should carry. With "Приховати розділ «Сторони» у формі створення документа" on, the person creating a document does not see that block and the template's parties are used.

## What it does not do
- The journal and the registering position can be replaced here but not emptied.
- New field values, access and parties of the template do not reach documents already created.
- Registration "Автоматично" needs a journal in the document: a template without a journal gives documents that are not registered -> `../registration/register-document.md`.

## What happens by itself and to others
- A field added to the template, and its conditions, act at once in documents already created from it. A field removed from it disappears from them, unless something else gives it to them, such as their type; the values are kept and show again when it is added back, but its "Умови редагування в шаблоні" have to be set anew.
- **Cannot be undone:** a condition that hides or clears a field can erase its value, in existing documents too.
- A required field left empty stops registration, and while it is empty the rules do not remove their outdated rows.
- **Opens access:** those listed in "Доступ до документа" get access to each new document.

## Limits
A mandatory mark also applies to unregistered documents that already exist.

## Undo
Change the setting back. Values erased by a condition do not come back; documents already created keep the access they got.

## Related
- `../registration/register-document.md`
- `create-template.md`
