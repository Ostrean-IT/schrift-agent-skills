# Stop a document with incomplete counterparty data

**Asks like:** не пускати договір без коду ЄДРПОУ, заборонити відправку без контактної особи, блокировать документ если у контрагента нет email, перевіряти дані сторони
**In short:** There is no built-in check: an automation rule looks at the parties of the document and blocks it. A party that is not in "Сторони" is not checked.
**Not this:** "was the company checked" -> `check-counterparty.md`; required fields of the document -> `../directories/required-and-restricted-fields.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Правила автоматизації": `../automation/create-rule.md`.
- API: `ImportDictionaries` to fill the missing data; automation rules are managed by the operations with `AutoRules` or `AutoRule` in their path.

## Who can
The right "Правила автоматизації" with change level: by default the owner, administrators and the role "Управління довідниками".

## Before you start
Switch on the function "Сторони документа" (a company setting, by default changed only by the owner) so that documents have parties: `../documents/fill-parties.md`.

## Already filled in
none

## Steps
1. No code: condition "Кількість контрагентів" above 0 and "Держ. Ідентифікатор" empty.
2. No contact person: condition "Кількість контактів" equal to 0 (only active contacts are counted).
3. Action "Блокування документа" with a reason that says what to fill.
4. Try it on one test document.

## What it does not do
- "Кількість контрагентів" does not count your own organizations.
- "Кількість контактів" counts contact persons, not e-mail addresses. With no counterparty in the document it has no value, so "equal to 0" does not match; catch that case by "Кількість контрагентів" 0.
- It does not fill the data.

## What happens by itself and to others
The blocked document stops in its route and its action buttons are hidden for everyone: `../documents/document-is-blocked.md`.

## Limits
A block of a working rule cannot be lifted by hand, except when automation is stopped in this document (`../documents/document-is-blocked.md`); fix the data, then "Оновити".

## Undo
Switch the rule off or narrow its conditions: `../automation/stop-rules.md`.

## Related
- `../automation/rule-conditions.md`
- `change-counterparty.md`
