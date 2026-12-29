# Let someone see every document of a journal

**Asks like:** щоб бухгалтер бачив усі вхідні, доступ аудитору ко всем документам, керівник не бачить документи відділу, чому він бачить ще не зареєстровані проєкти
**In short:** Tick "Читання" for the position in the journal: it sees the documents without being invited, including drafts that already have this journal. "Реєстрація" alone is not enough.
**Not this:** access to one document -> `../documents/open-access.md`; who may register -> `journals.md`.

## Where
- "Адміністрування" -> "Журнали реєстрації" -> journal -> tab "Доступ" -> "Редагувати" -> tick "Читання" for the position.
- API: `UpdateJournalPositions` (changes access to many documents at once).

## Who can
Whoever may change journals -> `journals.md`.

## Before you start
Ask whether unfinished drafts may be seen: a confidential document should not get this journal before it is ready.

## Already filled in
No position gets "Читання" by itself.

## Steps
1. Open the journal and its "Доступ" tab.
2. Tick "Читання" for the needed positions and save.

## What it does not do
- Does not show documents with a higher access level than the position has, documents closed to new participants, rejected or deleted ones, or finished group signing.
- Does not let the position register.

## What happens by itself and to others
- **Opens access:** the position sees every document of the journal, past and future, and drafts from the moment the journal is set in them.
- The recalculation takes some time.
- Documents seen only through the journal are not handed over together with the position's objects.

## Limits
Works for valuables of the journal too.

## Undo
Untick "Читання": it takes back only what came through the journal; a position that got a document another way keeps it. To hide one document, raise its access level above the position's, or, only before it is registered, choose another journal.

## Related
- `journals.md`
- `../documents/who-has-access.md`
