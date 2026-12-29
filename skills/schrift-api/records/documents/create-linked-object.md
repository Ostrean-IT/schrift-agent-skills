# Create a linked object from a document

**Asks like:** створити задачу по документу, відповідь на вхідний лист, ответное письмо на входящее, завести чат по договору, папка для документа
**In short:** Creates a new document, task, chat, folder, valuable or letter already linked to this one. The link does not show the source to anyone.
**Not this:** linking two existing objects -> `links-between-documents.md`; the same content again -> `copy-document.md`.

## Where
- Open the document -> actions menu -> "Створити пов'язаний об'єкт".
- API: create the object (`CreateDocument` or the task or chat operation), then `AddDocumentLink`.

## Who can
Those who can open the source and have a role that allows actions (a read-only role does not) and may create that object.

## Before you start
Know who should see what: the step after creation works both ways - it can open the source to the new participants and a new document to the participants of the source.

## Already filled in
The link to the source is preset as "На додаток"; change it to "У відповідь" for a reply. The content of the source is not copied.

## Steps
1. Choose what to create.
2. Fill the form and create.
3. In the access step after creation tick the source objects the new participants must see. A new linked document is already ticked there for the participants of the source: untick it if they must not see it.
   - **Opens access:** "Продовжити" opens every ticked object to everyone listed in the step; "Скасувати" opens nothing.

## What it does not do
- The link alone gives no access to the source: without that step the new participants see only the new object.
- Does not copy text or files: for that use `copy-document.md`.

## What happens by itself and to others
The link is shown in "Зв'язки" of both objects, and the package of linked objects gathers their events, files and tasks.

## Limits
none

## Undo
Delete the link (`links-between-documents.md`) or the new object; access already opened is taken back separately: `close-access.md`.

## Related
- `../tasks/task-for-document.md`
- `../registration/reserve-number.md` - when the reply needs its number before signing
