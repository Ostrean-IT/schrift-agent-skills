# Load the structure from an accounting or HR system

**Asks like:** вивантажувати оргструктуру з BAS, синхронізація з 1С кадри, интеграция структуры и сотрудников, чому зникли дані відпусток, після імпорту зламався порядок посад
**In short:** the outside system owns structure and people and sends them by keys; departments before positions, positions before people; send fixed packages once; a repeated run must change nothing.
**Not this:** the API operations themselves -> `../people/sync-structure-and-employees-by-api.md`; a one-time file -> `../people/import-employees.md`.

## When it fits
The company keeps staff in an accounting or HR system and wants Schrift to follow it.

## What is there already
- Package import with external keys -> `../people/sync-structure-and-employees-by-api.md`.

## Ways companies took
- Seen in more than one company: an outside system sends structure and people with its own external keys.
- Seen in one company: packages on schedule; departments, then positions, then assignments; the company owner left out of the sync.

## Ask first
- Which system is the source for each thing: departments, positions, people, assignments, contacts.
- Is there a stable key for each, and will it ever change.
- Who reads the errors of the sync, and how often packages repeat.

## Order
1. Agree keys and the source of each thing.
2. Load departments, then positions, then people, then assignments.
3. Run the same package a second time: nothing should change.
4. Switch on the schedule; someone reads refusals daily in the first weeks.

## Went wrong
- When one item in a package is refused, the whole package is cancelled, the changes of people without an error too; correct the item and send all of it again -> `../people/sync-structure-and-employees-by-api.md`.
- When the client system repeats a failing package, a flow of errors looks like a broken service: fix all refusals, then send once.
- When a repeated package without changes reports changes, send the package and the answer to support.

## How to see it works
A repeated package without changes reports nothing changed; refusals are zero for a week.

## Records
- `../people/sync-structure-and-employees-by-api.md`
- `../api/directories-sync.md`
