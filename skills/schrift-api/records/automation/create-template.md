# Make a document template

**Asks like:** як створити шаблон договору, щоб усі робили документи однаково, сделать шаблон документа с готовым файлом и маршрутом, я створив шаблон а його ніхто не бачить, додати таблицю товарів у шаблон
**In short:** A template pre-fills new documents of one kind: subject, files, signing route, registration, access, fields. A new template is offered to nobody until "Доступний співробітникам для вибору" is switched on.
**Not this:** who may use it -> `template-access.md`; a text for e-mails -> `letter-template.md`; put another template on a ready document -> `../documents/change-document-template.md`.

## Where
- "Адміністрування" -> "Документообіг" -> "Шаблони документів", button "Шаблон".
- API: `CreateTemplate`, `UpdateTemplate`, `CreateTemplateFiles`, `CreateTemplatePlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи документів".

## Before you start
- The document type and direction exist; for preset registration, the journal too.
- Have the files at hand.

## Already filled in
- The create window preselects the first document type in the list and the internal direction: change them if needed.
- A new template is not available for choosing.
- A template for incoming documents starts with automatic registration on.

## Steps
1. Press "Шаблон", give a name that is free within its direction, choose type and direction, create. With "Додаткові типи" on the card the person creating a document picks one of the allowed types.
2. On the card fill what every such document needs: "Тема", "Призначення шаблону" (shown to people choosing a template), "Інструкція щодо створення документа", files, "Додаткові атрибути".
3. Route -> `template-route.md`. Registration and fields -> `template-registration-and-fields.md`. Places filled in inside a DOCX file -> `template-content-fields.md`.
4. For tables of goods or services add their types in "Типи специфікацій"; one marked as mandatory stops registration while the table has no rows -> `../directories/specification-types.md`.
5. Check "Хто може створювати документи за шаблоном".
6. Switch on "Доступний співробітникам для вибору". Every change on the card is saved at once, there is no separate save.

## What it does not do
- The route from a template does not start sending by itself: the creation form opens with "Автонаправлення" off.
- A template for documents is not a template for e-mails.

## What happens by itself and to others
- Documents already created are not rebuilt: a new route, files or texts reach only documents created later. Three things act on existing documents of the template at once: its fields with their editing conditions (`template-registration-and-fields.md`), the text of "Інструкція щодо створення документа", which people open from the document, and a type removed from "Типи специфікацій": that table disappears from the documents with its rows, and shows again when the type is put back. An added type gives a table only to documents created later.
- **Does not work when:** the template is archived, not switched on, closed to the person's position, or its "Рівень доступу" is above theirs: they do not see it in the creation form -> `template-access.md`.

## Limits
- Without a template, documents cannot be created at all if the company has switched that off -> `../documents/create-without-template.md`.

## Undo
Switch "Доступний співробітникам для вибору" off, or archive the template -> `archive-copy-delete-template.md`. Documents created from it stay.

## Related
- creating a document from it -> `../documents/create-document.md`
