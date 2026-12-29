# Keep a document confidential with the access level

**Asks like:** закрити документ від сторонніх співробітників, конфіденційний договір, секретный документ только для директора, изменить уровень доступа
**In short:** Raising the level hides the object from employees with a lower level, but does not close it to an outside person who has a guest or public link.
**Not this:** set an employee's own level -> `../people/change-employee-access-level.md`; remove one person -> `close-access.md`; who may edit -> `who-has-access.md`.

## Where
- "Налаштування доступу" of the object -> "Рівень доступу" ("Базовий", "Конфіденційний", "Секретний"); action "Змінити рівень доступу".
- API: `ChangeDocumentAccessLevel`; `AccessLevel` in `CreateDocument`.

## Who can
A position that has access to the object, may act on documents ("Об'єкти - Дії") and whose own level is stricter than "Базовий"; it need not be the owner. Neither the old nor the new level may be stricter than yours.

## Before you start
The level is not a list of people: it hides the object only from those whose level is lower. "Конфіденційний" hides it from "Базовий" people only, and people assigned on screen have "Конфіденційний" by default, so to leave a few people also close the others' access (`close-access.md`). Those who read the registration journal see it too if their level is enough.
Check who must keep working on it: everybody with a lower level loses sight of it. An acting person or a referent may have a lower level than the staff employee.

## Already filled in
A new object usually starts "Базовий"; a template may set another level.

## Steps
1. Open "Налаштування доступу".
2. Choose the level in "Рівень доступу".
3. Close the access of outside people who must not read it any more (`close-access.md`): a guest link that is only deactivated comes on again with the next event for that contact (`guest-link.md`). Deactivate the "Загальний доступ" link separately (`public-access.md`).

## What it does not do
- Does not add anyone.
- **Does not work when:** you want another level for one task of a registered document: the task has the level of its document and is changed only there.
- Does not close the document to anyone with a guest link or the "Загальний доступ" link.
- Does not hide it from a person working in superadmin mode (`../people/superadmin-mode.md`); the role "Адміністратор" by itself does not bypass the level, but whoever may change "Організаційна структура та Співробітники" can raise a level.
- Does not take back what was already read or downloaded.

## What happens by itself and to others
- The level spreads to events, tasks and files; on a very large document this finishes in the background.
- People who no longer see the object lose it, its events counted as read.

## Limits
For routine secrecy set the level in the template; a template with a high level is not seen by employees with a lower one. A rule can also revoke access.

## Undo
Choose the old level again; you must be allowed to see both levels.

## Related
- after: `guest-link.md`
- instead: `close-access.md`
