# Mandatory fields and who may edit them

**Asks like:** зробити поле обов'язковим, как запретить менять сумму, хто може редагувати поле, чому поле тільки для читання, партнер не бачить поле
**In short:** An attribute card, or a template, sets who may edit a field, when, which values are offered and what outsiders see.
**Not this:** creating the field -> `own-fields.md`; changing fields after signing -> `../documents/edit-signed-or-registered.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Атрибути": the attribute card.
- Template card: "Додаткові атрибути", the filter icon "Умови редагування в шаблоні"; tables in "Типи специфікацій".
- API: `CreateProperty`, `UpdateProperty`, `UpdateTemplate`.

## Who can
By default the owner, an administrator and the "Управління довідниками" role. A custom role needs "Атрибути та користувацькі довідники" for the attribute card and "Шаблони та типи документів" for a template.

## Before you start
The attribute exists.

## Already filled in
"Для зовнішніх" is "Не передавати": guests and partners do not get the value.

## Steps
1. "Обов'язковий": the creation form does not create the document until a shown, editable field is filled.
2. "Хто може редагувати": positions, departments, organizations or a formula; others see the value. A formula that points to a department or organization gives the right to the positions in it; an empty result gives it to nobody. Empty: anyone who may change the document.
3. "Умови редагування": when the field is open. "Фільтр значень (за формулою)": which values are offered. For organizations, contacts and fields with several employees the list is not narrowed, but a value outside the filter is refused on saving.
4. "Тільки для читання": nobody fills it in by hand. "Для зовнішніх": "Лише бачить" or "Бачить і редагує" (only for text, number, date and checkbox fields).
5. A block filled in a template replaces the same block of the attribute for documents of that template.

## What it does not do
- A template can replace who may edit, the editing conditions and the value filter of a field, but not "Для зовнішніх": that is set only on the field itself.
- Who may edit, editing conditions, value filter and "Для зовнішніх" exist for fields of documents, document types and templates only, not of counterparties or employees.
- **Another way:** restrictions hold people and API requests, but not automation rules, fill formulas and template values: those write into a field closed by "Хто може редагувати" or "Тільки для читання". A fill formula still obeys the value filter and an editing condition on other fields.
- A template cannot make a field "Обов'язковий" or take the mark off: the mark is set on the attribute and holds in every document that has the field.
- **Another way:** to hold back only the documents of some templates, an automation rule blocks them while the field is empty -> `../documents/document-is-blocked.md`.

## What happens by itself and to others
- The creation form shows a field with who may edit, editing conditions or a value filter only when what is already filled in opens it for you; it may appear while you type. A field whose condition reads parties, recipients, signers, tags or the number, and a link to a document, are filled in the card later.
- **Does not work when:** a required field is closed or hidden and empty: the document is created, but not registered. Signing is not held by empty card fields, but an empty field inside a template DOCX file stops a signer who may change that file.
- An empty field you may edit is filled by itself when the filter leaves a single value.
- Registration rejects every mandatory active field that is empty, whatever the reason it is closed (one exception: an empty directory reference with nothing to choose).
- **Opens access:** "Для зовнішніх" cannot be changed, not even narrowed, once the field has a value in any document. To close it make a new field and deactivate the old one: while the old one is active, outsiders keep seeing the values already entered. What a partner has already received cannot be promised to disappear.
- A field added to a template, and its conditions, act at once in documents already created from it.

## Limits
A mandatory mark also applies to existing unregistered documents.

## Undo
Take the mark or the condition off. Values erased by a condition do not come back. A field taken out of a template loses its conditions there; adding it back does not restore them.

## Related
- `own-fields.md`
- `../documents/document-is-blocked.md` - hold a document until a condition is met
