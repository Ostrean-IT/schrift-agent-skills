# Set a reminder for a meeting

**Asks like:** нагадати про зустріч, чому не прийшло нагадування, напоминание за день до события, як прибрати нагадування, нагадування колезі
**In short:** Each participant sets their own reminders on an event. The most costly slip: expecting the organizer to set them for others.
**Not this:** a reminder for a task or document -> the reminder of that task; "Відкладені" in the feed has no date -> `../communications/clear-unread.md`.

## Where
- The event window, the reminder block ("Додати нагадування").
- API: `AddCalendarEventReminder`, `UpdateCalendarEventReminder`, `DeleteCalendarEventReminder`.

## Who can
Only a position that is among the participants and has not declined; for others the block is hidden or cannot be changed.

## Before you start
none

## Already filled in
A new event starts with one reminder 15 minutes before, for its creator. Other participants have none until they set one; pressing "Прийняти" in the web app adds a 15-minute one if they had none.

## Steps
1. Open the event.
2. Add or change the reminder: "У момент події", "За 5 хвилин" ... "За 1 годину", "За 2 години", "У день події (09:00)", "За 1 день (о 09:00)", "За 2 дні (о 09:00)".
3. Save.

## What it does not do
- Sends no e-mail: the only working kind in the web app is "Нагадування".
- Reading the event does not cancel a reminder that is still waiting.
- Does not remind other participants.

## What happens by itself and to others
- The reminder comes as a notification in the open web or desktop app (Windows too) and as a push to the phone and the macOS app; see `../communications/push-and-live-signals.md`.
- For a series, reminders are prepared about 12 weeks ahead and refilled daily.
- Declining the meeting or cancelling it removes its reminders.
- The reminder belongs to the position that set it, not to the person's other positions.

## Limits
The number of reminders on one event is not limited.

## Undo
Delete the reminder; the waiting signal is then cancelled.

## Related
- the event itself: `schedule-meeting.md`
- answering: `answer-or-move-meeting.md`
