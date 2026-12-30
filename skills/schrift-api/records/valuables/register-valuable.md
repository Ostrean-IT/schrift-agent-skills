# Register a valuable

**Asks like:** поставити майно на облік, как добавить ценность, видати ноутбук співробітнику, де створити матеріальну цінність, виправити тип цінності, де мої цінності
**In short:** A valuable is created in "Цінності" with a storage place, type and journal and gets its number at once. The creator's position becomes responsible.
**Not this:** passing it to another person -> `hand-over-or-write-off.md`.

## Where
- "Цінності" -> "Створити".
- The list opens on the filter "Контрольні" (valuables with an open transfer, write-off or inventory task); "Мої цінності" are those your position holds, "Усі" - all you have access to.
- API: `CreateMaterialValuable`, `UpdateMaterialValuable`, `ListMaterialValuables`, `GetMaterialValuableMovement`.

## Who can
An employee whose position may register in a journal for valuables -> `../registration/journal-readers.md`. Read right on the journal also shows its valuables.

## Before you start
A journal for valuables, a type and a storage place -> `../directories/document-types.md`.

## Already filled in
The number comes from the journal; the creation date is the registration date.

## Steps
1. Press "Створити".
2. Fill the name, access level, "Місце зберігання", type and journal; all are mandatory. A storage place that is not in the list can be created right there.
3. Add scans or photos and save.
4. To issue it to someone, hand it over and wait for acceptance.

## What it does not do
- The creation window has no field for the responsible person: it is the creator. Another person becomes responsible only by accepting a transfer.
- There is no separate registration step.
- On the web card the type is not changed; a wrong type is fixed by a new valuable, while `UpdateMaterialValuable` can change it.

## What happens by itself and to others
The new valuable appears in an open inventory task of its holder.

## Limits
"Копіювати" opens the creation window with the data of an existing valuable.

## Undo
Deletion and restore work as for other objects. The next valuable takes the highest number in use plus one, so the number of a deleted valuable goes to the next one if it was the last; a gap in the middle stays.

## Related
- `hand-over-or-write-off.md`
- `inventory.md`
