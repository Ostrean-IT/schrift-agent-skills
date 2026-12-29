# Own fields (attributes) of documents and other records

**Asks like:** додати своє поле в документ, как добавить поле "номер договора", потрібен атрибут бюджету, чи можна свій реквізит у контрагента, змінити тип поля
**In short:** Attributes add fields that Schrift does not have to documents, counterparties, employees and other records.
**Not this:** who may edit a field and mandatory fields -> `required-and-restricted-fields.md`; values from your own list -> `own-lists.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Атрибути", or the settings of a template.
- API: `ListProperties`, `CreateProperty`, `UpdateProperty`, `UpdatePropertyActive`, `DeleteProperty`.

## Who can
The owner, an administrator, the "Управління довідниками" role, or a custom role with "Атрибути та користувацькі довідники".

## Before you start
Decide where the field is used ("Використовується для"). For a list of values create the list first -> `own-lists.md`.

## Already filled in
A new attribute is switched off and mandatory, and "Використовується для всіх записів" is ticked.

## Steps
1. Create the attribute: name, type (text, whole number, date, date and time, checkbox, own list, system directory). A link to another document -> `document-attribute.md`.
2. Take off "Обов'язковий" if it is not needed, then mark "Активний".
3. To keep it only in some records, untick "Використовується для всіх записів" and add it to a template or type.
4. "Показувати значення радіокнопками" makes a short list one click; it exists only for a field with one value from an own list.
5. "Заповнювати за формулою" (document fields): Schrift writes the result itself, for example the region of the chosen city.

## What it does not do
- The type and "Використовується для" do not change once a value is saved. Use "Скопіювати", change the copy and use it instead.
- "Видалити" works only for an unused attribute.
- The formula runs when a document is created and when a field it reads changes; changing the formula, a directory or other data of the document does not start it, and existing documents are not refilled. A value typed by hand stays until the next such change. It writes regardless of the user's rights, but not a value outside the value filter, nor while an editing condition on fields fails, nor text in a company with encryption.
- The attribute screen does not accept two attributes with one name. A copy does not take the group, access and formulas.

## What happens by itself and to others
- An activated attribute acts at once in all records it is used in. An active mandatory one blocks registration, by hand and automatic, of existing unregistered documents it applies to where it is empty (except a list field with nothing to choose).
**Cannot be undone:** in documents, when another field changes and the value filter, or an editing condition that checks only other fields, stops matching, the value already entered is erased.
- "Деактивувати" keeps saved values read-only; the conditions of this field in templates are removed. Rules and functions that already use the field keep working and show it as "Деактивований".
- After "Використовується для всіх записів" is taken off, the field stays where it is already filled: a document field in those very documents, a field used for templates or document types in every document of the templates or types that have a filled one. The rest lose it.
- A counterparty can have a field that holds another counterparty: "Використовується для" "Контрагенти", type "Системний довідник", directory "Контрагенти"; the value is stored on that card only.

## Limits
A text field takes up to 200 characters on the card and has no input mask. "Числове" takes whole numbers only and drops leading zeros: codes like 007 or 12-34/5 need a text field.

## Undo
Activate again. Removed template conditions and erased values do not come back.

## Related
- `required-and-restricted-fields.md`
- `value-attributes.md`
- `changes-reach-users.md`
- `../documents/edit-signed-or-registered.md`
