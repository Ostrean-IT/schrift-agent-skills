# Archive, restore or delete a position

**Asks like:** видалити посаду, скоротити посаду, закрити посаду, кнопка архівувати неактивна, не можу видалити посаду, вернуть должность из архива
**In short:** A used position is archived, not deleted. Archiving does not pass on its documents and does not close its tasks: they stay on a position nobody works on.
**Not this:** taking the person off it -> `end-assignment.md`; the full order when a position is abolished -> `abolish-or-merge-positions.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> "Архівувати", "Активувати" or "Видалити". Archived positions are visible with "Архів" switched on.
API: `UpdatePosition` (`IsActive`), `DeletePosition`. A key "for AI" is refused for both until the company allows it irreversible actions. A position named in the company settings (rules, templates, mailing groups) cannot be deleted.

## Who can
The right "Організаційна структура та Співробітники", column "Зміна". An administrator of a department - for positions of own and child departments.

## Before you start
**Does not work when:** archiving is refused ("Посаду {назва} не можна деактивувати", or the button is disabled with a hint) while the position:
- has a current assignment, also of a blocked person;
- is "Керівник підрозділу" somewhere: "Посада є керівником таких підрозділів: ..." - choose another head there;
- is somebody's "Функціональний керівник";
- is linked with a position of the legal structure;
- holds valuables: "Не вдалося архівувати посаду «…»: за нею числяться матеріальні цінності (…). Спочатку передайте їх іншій посаді.";

Activation needs an active department: "Посаду {назва} не можна активувати, поки її підрозділ неактивний".
Deletion needs no trace of use at all: "Щоб видалити посаду, у неї не повинно бути призначень, доступу до об'єктів та зв'язків у розділі Налаштування". Ended assignments count too.

## Already filled in
none

## Steps
1. See "Інформація про доступ до об'єктів системи" in the tab "Відомості": what the position still holds.
2. Pass the work on -> `hand-over-position-work.md`, then end the assignments.
3. "Архівувати" -> confirm "Архівувати посаду?" (the question can be switched off for next time).
4. To return: "Архів" on, open it -> "Активувати" -> confirm.

## What it does not do
- Open tasks, unregistered documents and requests for signature do not stop archiving, do not move and do not close; there is no warning about them.
- A future assignment does not stop archiving either.

## What happens by itself and to others
- The position loses the right to communicate, to work with journals and to act.
- Its settings are kept and act again after activation; check then the right to read journals, as the window reminds.
- The button for changing access to its objects is shown only for an active position; through the API tasks can still be closed or passed after archiving.
- **Cannot be undone:** deletion removes its roles, communication rules, journal rights and administration of departments.

## Limits
Deletion in practice suits only a position created by mistake.

## Undo
Archiving - by "Активувати"; people are assigned again. Deletion - impossible.

## Related
- needs first: `hand-over-position-work.md` - what is not passed on stays there
- needs first: `end-assignment.md`
- usually next: `delete-department.md`
