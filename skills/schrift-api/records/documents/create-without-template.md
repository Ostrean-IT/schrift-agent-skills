# Allow or forbid documents without a template

**Asks like:** заборонити створювати документи без шаблону, немає кнопки "Створити без шаблону", чтобы все создавали только по шаблонам, пише що документи створюються лише за шаблонами
**In short:** One company setting decides whether people may create a document from scratch. Switch it off only after every kind of document has a template people can use.
**Not this:** limiting who may use one template -> `../automation/template-access.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування" -> "Дозволити створення документів без використання шаблонів" -> the checkbox "Створювати документи за шаблонами і без шаблонів" -> save.
- API: look for the operation in the OpenAPI file.

## Who can
A position with the right "Загальні налаштування" (change; by default only the role "Власник"). An administrator sees the setting but cannot change it.

## Before you start
Check that each kind of document has a template that is available to the people who create it, otherwise they are left with nothing to choose.

## Already filled in
Documents without a template are allowed.

## Steps
1. Open the settings.
2. Clear the checkbox to forbid (tick it to allow).
3. Save.

## What it does not do
- Does not change documents that already exist. Before December 2026 the ban only hid the choice on the screen: a copy of a document without a template, or a document created through the API, was still made without one. Such older documents remain.
- Does not stop documents that arrive by themselves from exchange services or public signing.

## What happens by itself and to others
- "Створити без шаблону" disappears from the creation form.
- Creating through the web app, the mobile app or the API without a template is refused: "У компанії документи створюються лише за шаблонами. Оберіть шаблон документа". A template must be chosen.
- A document made without a template can no longer be copied: "Створити копію" is hidden for it.

## Limits
none

## Undo
Tick the checkbox again and save.

## Related
- usually next: `../automation/create-template.md`
- settings in general: `../company/general-settings.md`
