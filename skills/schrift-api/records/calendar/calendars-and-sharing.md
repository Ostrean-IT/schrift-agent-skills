# Calendars: create, show and share

**Asks like:** створити календар, показати календар колеги, дати доступ до свого календаря, добавить календарь отдела, колега бачить тільки «Зайнято», як побачити місяць або список подій
**In short:** A calendar groups events and can be shown to others. The most costly slip: sharing a calendar does not open the meetings in it.
**Not this:** linking Outlook -> `microsoft-sync.md`; inviting a person to one meeting -> `schedule-meeting.md`; access to a document -> the document's own access.

## Where
- "Календар" -> the calendar list: your own and "Доступні мені".
- New: "Створити новий календар".
- API: `ListCalendars`, `CreateCalendar`, `UpdateCalendar`.

## Who can
Your own calendars can be shared by you; a calendar of another person cannot be re-shared from the list.

## Before you start
A first calendar is created by itself when you open the section and have none.

## Already filled in
Which calendars are ticked is remembered in the browser, not for your account.

## Steps
1. Press "Створити новий календар", give a short name and choose the type (own types -> `../directories/calendar-lists.md`).
2. To share, press "Надання доступу" on your own calendar and add people in the window "Доступ до календаря".
3. Tick the calendars to be drawn; colours follow the order of the list.
4. Choose the view: "День", "Тиждень", "Місяць" or "Розклад" (a list of events in order); "Сьогодні" returns to the current day.

## What it does not do
- Sharing shows the calendar, but does not give access to the events' documents; a person with no other access to an event (not a participant, nor acting or referent for one) may still see only that the time is taken.
- **Another way:** to show a colleague what a meeting is about, invite them to it or give them access to that event itself; by default they can then also move it by dragging -> `answer-or-move-meeting.md`.
- Deadlines and reminders of tasks are not drawn in this calendar -> `../tasks/what-today.md`.
- The web list has no button to delete a calendar.
- Sharing does not let an assistant change or cancel your meetings: that takes working from your position, `../people/substitute-during-absence.md`.
- Calendar choice does not move meetings.

## What happens by itself and to others
- **Opens access:** the people you add see the calendar in "Доступні мені".
- **Sends a message:** a contact added there instead of a colleague gets guest access from outside and, if an e-mail address is on the card, a letter with a link.
- Participants of a meeting see it in their own calendar; the system picks, and may create, a calendar for them.
- The availability schedule shows busy time of others without opening their events.

## Limits
The number of calendars of one person is not limited.

## Undo
Open the calendar's details (the icon beside its name) and close the person's access there. Meetings where they are a participant stay with them, and as your acting person or referent they still work with your calendar.

## Related
- usually next: `schedule-meeting.md`
- Outlook copy: `microsoft-sync.md`
