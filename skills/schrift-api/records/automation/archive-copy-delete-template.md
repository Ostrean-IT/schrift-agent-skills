# Archive, copy or delete a template

**Asks like:** прибрати старий шаблон, видалити шаблон не виходить кнопка сіра, скопіювати шаблон договору, поменять тип документа в шаблоне, архівувати шаблон
**In short:** To stop using a template, archive it: it can be brought back. Deleting is for good and works only for a template nothing refers to.
**Not this:** hide it for a while without archiving -> switch off "Доступний співробітникам для вибору"; e-mail templates -> `letter-template.md`.

## Where
- Template card: "Скопіювати", "Архівувати" (or "Активувати"), "Видалити". The archive is under "Архів".
- API: `CopyTemplate`, `UpdateTemplate` (active flag), `DeleteTemplate`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи документів".

## Before you start
- Archiving: check whether automation rules put this template on documents (action "Змінити документ").
- Type or direction: both can be changed only while no document was created from the template; after that copy the template and change the copy.

## Already filled in
The copy gets a number added to the name. It carries the route, files, field values and conditions, tags, parties, access list, additional types and table types.

## Steps
1. Archive: press "Архівувати", confirm "Архівувати шаблон документа?".
2. Copy: press "Скопіювати" (only on an active template: activate an archived one first), correct the copy, then switch on "Доступний співробітникам для вибору": a copy is not offered until then.
3. Delete: on an active template press "Видалити" and confirm.

## What it does not do
- **Does not work when:** "Видалити" is grey if documents were created from the template ("Щоб видалити запис, не повинно бути створених за ним документів"), if it is archived, or without the right. It is also refused while rules, fields or other settings name the template.
- Archiving does not touch existing documents, and the template's field conditions keep acting on them.

## What happens by itself and to others
- An archived template is not offered when a document is created.
- A rule that sets an archived template gets a setting error: fix the rule.

## Limits
Additional document types can be added at any time; one can be removed only while no document of the template has it.

## Undo
- Archive: "Активувати" under "Архів"; check the switch "Доступний співробітникам для вибору" after it.
- Copy: delete it while unused.
- **Cannot be undone:** "Видалити" removes the template for good; documents already made stay.

## Related
- `create-template.md`
- the type of one document -> `../documents/change-document-type.md`
