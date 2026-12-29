# Set up registration journals

**Asks like:** як створити журнал реєстрації, окремий журнал для вхідних, кто может регистрировать в журнале, не бачу журнал при реєстрації, заархівувати старий журнал
**In short:** A journal gives the number format and next number, and its rights say who may register in it. The right "Читання" opens every document of the journal, drafts included.
**Not this:** who sees documents through a journal -> `journal-readers.md`; how the number looks -> `number-format.md`.

## Where
- "Адміністрування" -> "Журнали реєстрації": "Новий журнал" ("Організація", "Підрозділ", name, index, kind: internal, incoming, outgoing, valuables).
- Rights: journal -> tab "Доступ" -> "Редагувати": "Реєстрація", "Читання"; or "Організаційна структура" -> position -> tab "Журнали".
- API: `CreateJournal`, `UpdateJournalPositions`, `UpdatePositionJournals`; look for the other journal operations in the OpenAPI file.

## Who can
Owner, administrator, a department administrator (their departments), the role "Управління довідниками" or a custom role with the right "Журнали реєстрації". The tab "Журнали" of a position needs another right, "Організаційна структура та Співробітники", which the role "Управління довідниками" does not have.

## Before you start
A department created with its own set of journals gets four of them; otherwise give its positions access to existing ones.

## Already filled in
- A new journal is active, allows manual numbers and has the format department code, journal index, number.
- A new functional position gets "Реєстрація" (not "Читання") in every active journal of its department.

## Steps
1. Create the journal.
2. Set the format and periodic reset in "Формат нумерації".
3. Give "Реєстрація" to the registrars, "Читання" to those who must see everything.

## What it does not do
- "Реєстрація" alone shows no other people's documents.
- Rights to other departments' journals are not given automatically.
- Missing journal in the registration list: no right, the journal is archived or is for another kind of documents.

## What happens by itself and to others
- **Opens access:** ticking "Читання" opens all documents of the journal, past and future, including unregistered ones with this journal chosen, and recalculates access for some time.
- Removing it takes away only the access that came through the journal.

## Limits
- A journal can be deleted only while nothing refers to it (any document with this journal, unregistered drafts too, a template, a value of an own field, a rule or setting); positions with rights in it do not hinder; otherwise use "Архівувати": no new registrations, read access stays; the switch "Архів" shows archived ones.
- An archived journal gives no numbers, even for a number already reserved in it.

## Undo
"Активувати" an archived journal; change the ticks back. No "Активувати" button, or "Журнал … не можна активувати, поки його підрозділ неактивний": the department of the journal is switched off, activate it first.

## Related
- `journal-readers.md`
- `register-document.md`
