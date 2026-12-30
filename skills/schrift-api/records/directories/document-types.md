# Types of documents, e-mails, valuables, contacts, storage places and custom statuses

**Asks like:** як додати тип документа, где создать тип ценности, потрібне своє місце зберігання, додати свій етап "На оплаті", прибрати зайвий тип, чим тип документа відрізняється від шаблону і журналу, "Тип документів з такою назвою вже існує"
**In short:** Each kind of list has its own directory in "Адміністрування". A custom status is a company's own stage name shown as a badge and usable in filters.
**Not this:** the status on a document card -> `../documents/custom-status.md`; fields of your own -> `own-fields.md`.

## Where
- "Адміністрування" -> "Документообіг": "Типи документів", "Типи email", "Типи цінностей", "Місця зберігання".
- "Адміністрування" -> "Довідники": "Типи контактів". "Адміністрування" -> "Автоматизація": "Кастомні статуси".
- API: `CreateDocumentType`, `CreateEMailType`, `CreateMaterialValuableType`, `CreateLocation`, `CreateContactType`, `CreateCustomStateType`; each has list, update, switch-off and delete operations.

## Who can
The owner, an administrator, the "Управління довідниками" role, or a custom role with the right to change that directory: document types - "Шаблони та типи документів"; e-mail types - "Шаблони та типи email" (the web buttons also need "Шаблони та типи документів"); valuables types and storage places - "Типи цінностей"; contact types - "Типи контактів"; custom statuses - "Атрибути та користувацькі довідники".

## Before you start
none

## Already filled in
A newly registered company starts with these records, named in the language of its registration (Ukrainian names here); they are ordinary records, with the limits given below for default ones:
- document types "Документ", "Договір", "Email", "Службова записка", each with a template; e-mail types "Email" and "Маркетинг";
- valuables types "Сертифікат", "Договір", "Свідоцтво", "Ліцензія", "Печатка"; storage places "Сейф", "Кабінет", "Архів";
- contact types: four kinds of phone, two of e-mail, three of address, and Skype, Viber, Telegram, WhatsApp;
- no custom statuses.

## Steps
1. Open the directory, add the record with a name, save.
2. To retire a record, switch it off: objects already created keep it. Before switching off a document type, move the templates that use it to another type: employees can no longer create documents from them -> `../automation/create-template.md`.

## What it does not do
- A document type is a label that filters, rules and templates use; by itself it neither opens nor closes access. A template gives the content, fields and route (`../automation/create-template.md`), a journal gives the number and its readers (`../registration/journals.md`).
- A custom status does not replace the system status and does not assign itself to documents.
- It does not move existing documents to another type: the type can be changed only while a document is a draft, and with a template only to a type the template allows. Signed documents keep the old one.
- A rule action that sets a switched-off type skips that change without an error; switching the type on again does not repeat what was skipped.
- A record that is in use or named in settings (rules, templates and others) is not deleted; switch it off. A valuables type shows the delete button only while it is switched on.
- The company's default document type and default e-mail type are neither switched off nor deleted: choose another default in company settings first. Switching off or deleting the default contact type passes the default to another active one.

## What happens by itself and to others
- In a document the custom status is cleared when the system status changes, registration included.
- In tasks the first active custom status by order is put on every task that enters that system status, for everyone, unless the action itself names an active one.
- A template fixes the document type; the rule action "Змінити документ" can set a custom status.

## Limits
- "Тип документів з такою назвою вже існує" (the same for e-mail types, valuables types and storage places; through the API "Значення запису має бути унікальним") comes also when the record with this name is switched off: switch that one on again or take another name. For contact types only active ones of the same group count ("Такий тип вже існує").
- Neither the length of a name nor the number of records is limited.

## Undo
Switch the record on again. A deleted record is created anew.

## Related
- `../documents/custom-status.md`
- `changes-reach-users.md`
