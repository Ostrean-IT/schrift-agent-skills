# What a vacant position means

**Asks like:** посада вакантна, вакантно біля посади, чому не можна надіслати на посаду, що буде з документами вільної посади, есть только референт и ничего не может, знайти вільні посади
**In short:** A position with neither a staff holder nor an acting person is vacant: it cannot be written to, but its documents and tasks stay on it. A referent alone does not make it occupied.
**Not this:** the person is away but still assigned -> `substitute-during-absence.md`; closing the position -> `delete-position.md`.

## Where
"Адміністрування" -> "Довідники" -> "Організаційна структура": the department, tab "Посади" - the column "Призначення" is empty; or the position, tab "Призначення". Elsewhere the position is marked "Посада вакантна" / "Вакантно".
API: `ListPositions`, `GetPosition`. The tab "Посади" shows one department at a time.

## Who can
Seeing it needs the read right "Організаційна структура та Співробітники"; filling it - see `assign-person-to-position.md`.

## Before you start
none

## Already filled in
none

## Steps
1. Open the position, tab "Призначення".
2. Assign a person (staff, or "Виконання обов'язків" while you look for one), or pass its work on -> `hand-over-position-work.md`.

## What it does not do
- Becoming vacant does not archive the position, move its documents or close its tasks.
- Its roles, journal rights and headship of a department stay.

## What happens by itself and to others
- A position without a working employee is not offered for new communication: "Посада залишиться вакантною, комунікація з нею буде неможлива."; participants already in a working group stay.
- **Does not work when:** only a referent is on it: the referent can read its documents but not act, whatever roles are ticked.
- **Another way:** automation rules still send to a vacant position, unless the rule has "Виключати вакантні посади" ("Посади без штатного співробітника й без ВО не отримають дію; посада лише з референтом теж вакантна").
- As soon as a person is assigned, the position acts again with the roles of that assignment.

## Limits
A vacant position takes no place in the tariff: employees are counted, not positions. The number of vacant positions is not limited.

## Undo
Assign a person.

## Related
- usually next: `assign-person-to-position.md`
- when nobody will come: `abolish-or-merge-positions.md`
