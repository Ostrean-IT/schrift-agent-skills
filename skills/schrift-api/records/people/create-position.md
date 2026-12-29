# Create a position

**Asks like:** створити посаду, додати робоче місце, нова штатна одиниця, скопіювати посаду, які права у нової посади, создать должность без сотрудника
**In short:** Adds a workplace to a department. It gets the basic rights automatically, but the company's own roles, the right to view journals and access to old documents are not given.
**Not this:** adding a person -> `create-employee.md`; putting a person on an existing position -> `assign-person-to-position.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> "Створити" -> "Посада". Or: the department -> tab "Посади" -> the "+" button under the list, or "Посада" when the list is empty (only the name is asked).
API: `CreatePosition` (needs an external key; a key "for AI" may create positions without any extra permission from the company). Bulk: "Завантажити з файлу"; API `ImportDictionaries`, which is refused to a key "for AI" until the company allows it irreversible actions.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department - inside own and child departments, only from the department's card: the button "Створити" at the top is not shown to them.

## Before you start
The organisation and the department are active. If the department has no journals, the window warns: "У вибраному підрозділі немає журналів. Щоб надати посаді права на реєстрацію документів, додайте доступ до журналів з інших підрозділів".

## Already filled in
The window offers no choice of roles; what the position receives is listed below.

## Steps
1. "Створити" -> "Посада".
2. Fill "Назва", choose "Організація" (if several) and "Підрозділ".
3. "Перейти до призначення співробітника" to put a person at once, or "Створити без призначення" -> confirm "Створити посаду без призначення?".

## What it does not do
- Does not give the company's own roles, "Адміністратор" or "Управління довідниками" -> `give-role-to-position.md`.
- Does not give the right to view documents through journals, only to register.
- Does not open documents of the previous or a similar position -> `open-position-objects-to-another-position.md`. There is no "copy position".
- Without a person the position is vacant and cannot be written to -> `vacant-position.md`.

## What happens by itself and to others
- **Opens access:** the new position can register in journals and exchange information with its department, also while nobody works on it.
- Four basic roles: "Користувач, усі права", "Користувач, усі права крім підпису", "Користувач, лише перегляд", "Користувач, Score". Which of them the person has is set by the assignment.
- "Зовнішні комунікації" is added if the company setting "Автоматично призначати роль «Зовнішні комунікації» новим посадам" is on (it is on by default).
- The right to register in all active journals of the department.
- Mutual right to send information with all positions of the same department.
- It appears last in the department; the order is changed by dragging on the tab "Посади".

## Limits
A position of the legal structure gets no roles, journals or communication rights.

## Undo
A position that was never used can be deleted; a used one is archived -> `delete-position.md`.

## Related
- needs first: `create-department.md`
- usually next: `assign-person-to-position.md`
- usually next: `give-role-to-position.md`
