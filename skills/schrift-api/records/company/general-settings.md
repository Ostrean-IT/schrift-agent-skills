# Where the company-wide settings are and who changes them

**Asks like:** де налаштування компанії, як змінити правило для всіх, чому все сіре і не міняється, где настроить нумерацию и подписи, натиснув а нічого не змінилося, прибрати запис з історії змін, щоб нові документи могли редагувати всі учасники
**In short:** Most company-wide rules are on one tab, where nothing applies until "Зберегти" is pressed. By default only an owner can change them.
**Not this:** name, logo, language, address -> `company-profile-and-address.md`; two-factor sign-in and encryption -> tab "Безпека", `encryption-add-on.md` and `../account/require-two-factor.md`; personal settings -> `../account/own-profile-and-look.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Загальні налаштування".
API: ListCustomerSettings, UpdateCustomerSettings. An API key cannot change how long the change history or deleted files are kept (the term for deleted files is not on this tab), whether the action journal shows openings, the validation settings or the import of КЕП signatures, nor allow company data to go to the AI model.

## Who can
Seeing needs the right to see "Загальні налаштування"; changing needs the right to change them (by default only the owner; an administrator sees the fields greyed).

## Before you start
Changes affect everybody in the company.

## Already filled in
The current values. In a new company "Закривати доступ до особистих чатів при зміні призначеного співробітника" is off.

## Steps
1. Find the block: communication rules between positions, numbering of objects, who may edit new objects, templates, tags, AI data, validation, signing stages and signature kinds, stamps, deadlines and work schedule, valuables inventory, "Зберігання історії змін", "Видалення і зміна інформації".
2. Change the value.
3. Press "Зберегти". "Скасувати" drops unsaved changes.

"Право на редагування нового об'єкта системи за замовчуванням" ("Тільки у власника", "У всіх учасників робочої групи", "У зовнішніх контактів") is only the starting value for new objects: the author can change it in each one. The choice of owner or all participants is greyed while "Вільна постановка задач" is on.

## What it does not do
- A single record of "Історія змін" cannot be corrected or deleted by anybody; records go only by the storage term below.
- Closing private chats on a change of the assigned employee works only at the moment of such a change: switching it on does not close anything already open to the current holder.

## What happens by itself and to others
- **Cannot be undone:** with a term set in "Зберігання історії змін", older history records are deleted every night, except a few that the system relies on (assignments, counterparty changes, deleted tags).
- **Opens access:** company data leaves Schrift - with "Дозволити ШІ-помічнику передавати дані компанії моделі Azure OpenAI" on, the assistant passes to that model the data of the open document or task and the company settings that the employee may see. It covers the assistant only: task summaries and AI tags send data to Azure OpenAI separately (tags have their own setting, `../automation/rule-ai-tags.md`).
- On the free tariff the AI tag suggestions cannot be switched on.

## Limits
"Зберегти" refuses some wrong values, for example analytics weights that do not add up to 100% or a term in working hours as long as a working day.

## Undo
Set the old value and save. History already deleted does not come back.

## Related
- deadlines: `working-time-and-deadlines.md`
- who may write to whom: `../people/who-may-write-and-assign-tasks.md`
