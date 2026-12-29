# Lists of calendar types, event types and places

**Asks like:** додати переговорку в список місць, свої типи подій у календарі, прибрати зайвий тип события, чому не можна видалити тип календаря, змінити «Відсутність» на іншу назву
**In short:** Three company lists feed the calendar: types of calendars, types of events and places of meetings. The most costly slip: switching off every event type, because nobody can then save a new event in the web app.
**Not this:** creating a calendar or an event -> `../calendar/calendars-and-sharing.md`, `../calendar/schedule-meeting.md`; storage places of paper files are another list, "Місця зберігання"; types of documents -> `document-types.md`.

## Where
- "Адміністрування" -> group "Документообіг" -> "Типи календарів", "Тип події" or "Місце проведення".
- API: `ListCalendarTypes`, `ListCalendarEventTypes`, `ListCalendarEventLocations`, and create, update, switch and delete for each, for example `CreateCalendarEventLocation`, `UpdateCalendarEventLocationActive`.

## Who can
The right "Налаштування календаря": to see the lists, and to change them. By default the owner, the administrator and the holder of the role "Управління довідниками" have both.

## Before you start
none

## Already filled in
A new company has the calendar types "Посада" (the default one), "Корпоративний", "Свята"; the event types "Офлайн-зустріч", "Онлайн-зустріч", "Відсутність"; the places "Переговорна кімната", "Офіс", "Актова зала".

## Steps
1. Open the list and press "Додати"; type the name and leave the field: it is saved at once.
2. To rename, click the name in the row and type the new one.
3. To stop offering a value, clear "Активний" in its row.

## What it does not do
- A place is only a text in the event: nothing is booked, and two meetings may take the same room at one time.
- A row has a name and "Активний" only: no number of seats, address or colour.
- An empty name or one that is already in the list is not saved: the field is only highlighted.

## What happens by itself and to others
- A new name is shown in every event or calendar that already uses the value.
- A switched-off value is no longer offered. An event keeps its switched-off type; a switched-off place shows as an empty field on the event's card.
- The window of a new event offers the first event type by alphabet, so the names decide which one is preselected.

## Limits
- The delete button is shown only for a value that nothing uses; for a used one clear "Активний" instead.
- The default calendar type can be renamed, but neither switched off nor deleted.

## Undo
- A switched-off value can be switched on again.
- **Cannot be undone:** deleting a value; add it again by hand.

## Related
- where they are chosen: `../calendar/schedule-meeting.md`, `../calendar/calendars-and-sharing.md`
