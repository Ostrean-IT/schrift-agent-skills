# Answer, move or cancel a meeting

**Asks like:** прийняти запрошення на зустріч, відхилити нараду, перенести зустріч, отменить встречу, випадково перетягнув подію, чому не можу відмовитися
**In short:** A participant accepts or declines; the organizer moves or cancels. The most costly slip: dragging an event saves it for everyone at once, without a question and without a message to them.
**Not this:** a new meeting -> `schedule-meeting.md`; one date of a series -> `repeating-meeting.md`; removing an event from your Outlook -> `microsoft-sync.md`.

## Where
- "Календар", click the event: the answer buttons are on its card. Cancel is in the main menu of the event itself.
- API: `ConfirmCalendarEvent`, `RejectCalendarEvent`, `MoveCalendarEvent`, `UpdateCalendarEvent`, `CancelCalendarEvent`, `InviteCalendarEventAttendees`, `WithdrawCalendarEventAttendees`.

## Who can
- Every action needs the right "Об'єкти - Дії", answering included.
- Accept or decline: an invited position only; the organizer cannot answer.
- Cancel, and changing the time or the participants on the card: the organizer only. The organizer is a position: its new holder, acting person or referent gets these. A vacant position -> `../people/vacant-position.md`.
- **Another way:** while "Вільна постановка задач" is on (the default), a colleague who has access to the event and the right "Об'єкти - Дії" can still move it by dragging in the calendar. With it off, only the organizer or a position that may give tasks to the organizer can; a whole series also a position allowed to edit the event.
- The answer buttons are no longer offered after the meeting has ended.

## Before you start
An answer from the card applies to the whole series, unless you were invited only to particular dates: to skip one date, do not press "Відхилити"; tell the organizer.

## Already filled in
none

## Steps
1. Answer: open the event, press "Прийняти" or "Відхилити".
2. Move: open and change the dates, or drag the event. For a series choose "Тільки цю подію", "Цю та наступні події" or "Усі події".
3. Cancel: open the event menu and cancel. A one-time event is cancelled at once, without a confirmation question. For a series the window "Скасувати повторювану подію" offers "Тільки цю подію" or "Усі події"; the latter cancels past dates too.

## What it does not do
- Declining does not cancel the meeting for others.
- The same answer cannot be given twice.
- Cancelling does not tell participants: they get no message, so tell them yourself.
- Cancelling a whole event does not remove its copy from Outlook or Teams; see `microsoft-sync.md`.
- `MoveCalendarEvent` puts the event into another calendar; the time is changed with `UpdateCalendarEvent`.

## What happens by itself and to others
- Declining removes the event from your calendar; declining the whole event also removes your reminders. To change the answer before the end, open the event from its invitation in "Комунікації" and press "Прийняти".
- Moving a meeting changes it for all participants, but the web app sends them no message about the new time.
- **Sends a message:** on a saved event there is no save button for participants: leaving the field sends the change at once (a series asks which dates first). People you add are invited; withdrawing removes them from the meeting and notifies them, and they can still open the event.
- An outside contact is not in the participant list: removing participants does not close their access (close it in the event details, `../communications/message-recipients.md`).
- A refused move gives only a general error message, and the calendar is reloaded.
- Cancelling the whole event removes all its reminders.
- Dragging a single event saves immediately; any event you see can be grabbed, and without the right it returns to its place.

## Limits
Changing "this and following" creates a new series from that date.

## Undo
- A moved event can be moved back.
- A whole event cancelled by mistake: the position that cancelled it opens the event (the calendar no longer shows it) and in the tab "Події" removes the cancellation entry with "Видалити подію", within the company time limit (24 hours by default). The meeting is active again, but its reminders do not come back.
- **Cannot be undone:** one cancelled date of a series is not restored; create a separate meeting for it.

## Related
- series rules, ending a series from a date: `repeating-meeting.md`
- copy in Outlook: `microsoft-sync.md`
