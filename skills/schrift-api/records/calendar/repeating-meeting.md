# Make a meeting repeat and change the series

**Asks like:** зробити щотижневу нараду, повторювана подія, еженедельная встреча, змінити лише одну зустріч із серії, як скасувати всі наступні
**In short:** A series is set by "Повторювати"; it is changed for one date, this and later ones, or all, and cancelled for one date or all. The most costly slip: choosing "Усі події" when only one date was meant.
**Not this:** a one-time meeting -> `schedule-meeting.md`; accepting or declining -> `answer-or-move-meeting.md`; repeating tasks are a different thing.

## Where
- "Календар" -> the event window, the repeat field.
- API: `CreateCalendarEvent` with a recurrence rule, `UpdateCalendarEventOccurrence` for one date.

## Who can
The same as for any meeting: the right "Об'єкти - Дії"; the organizer changes the series on its card and cancels it, others may only be able to drag it -> `answer-or-move-meeting.md`. For a key "for AI", cancelling or changing the whole series needs irreversible actions allowed to it.

## Before you start
Decide the end of the series.

## Already filled in
The box "Повторювати" is off. Once ticked: "Щотижня", every week, "Завершується" "Ніколи".

## Steps
1. In the event window tick "Повторювати" and choose "Щодня", "Щотижня", "Щомісяця" or "Щорічно".
2. In "Завершується" choose "Ніколи", "Доти" (a date; the whole last day is included) or "Кількість".
3. Save.
4. Later, on a change, pick "Тільки цю подію", "Цю та наступні події" (not offered on the first date) or "Усі події".
5. To stop the series from now on and keep the past dates, do not cancel it: in the event set "Завершується" to "Доти" and the last date to keep. This change also goes to Outlook, while cancelling the whole series does not.
6. On cancel the choice is only "Тільки цю подію" or "Усі події"; there is no cancel of "this and following", and "Усі події" cancels past dates too. Cancelled dates, one or all, disappear from the Schrift calendar; the cancelled meeting itself is not deleted and can still be opened outside the calendar.
   - Click the button with the mouse: in this window Enter means "Усі події" and cancels the whole series.
   - Open the event from the calendar, on the date to cancel. Opened from elsewhere, it asks nothing and cancels the whole series.

## What it does not do
- For one date you cannot give the same answer you have already given for the whole series.
- Changing one date does not change the others.
- One participant cannot skip one date from the event card when invited to the whole series: "Відхилити" there declines all of it.

## What happens by itself and to others
- The series keeps the local time of the time zone in the author's profile, or of Kyiv if the profile has none, so it stays at the same clock time after daylight saving changes.
- Reminders are prepared ahead for about 12 weeks and refilled every day.
- **Sends a message:** "Цю та наступні події" creates a new event from that date and ends the old one there. Everyone on it is invited again, those who declined included, and earlier answers do not carry over. Files of the old event are not copied, and an outside contact invited earlier is not invited to the new one.
- Other changes apply for the participants of the dates concerned, without a message from the web app.
- A cancelled date is not announced to participants.
- Adding or removing participants on one date asks the same choice of dates.

## Limits
The video meeting of an event is one for the whole series; a split series gets its own.

## Undo
- A moved date can be moved back.
- **Cannot be undone:** one cancelled date is not restored; create a separate meeting for it. A whole series cancelled by mistake can be taken back for a short time -> `answer-or-move-meeting.md`, "Undo".

## Related
- answering one date or all: `answer-or-move-meeting.md`
- copy in Outlook: `microsoft-sync.md`
