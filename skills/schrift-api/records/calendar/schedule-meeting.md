# Schedule a meeting

**Asks like:** призначити зустріч, запросити колег на нараду, поставить встречу в календарь, як вказати переговорку, скільки людей можна запросити, створити подію з посиланням на відеозв'язок, чому кнопка «Зберегти» неактивна
**In short:** Creates a calendar event and invites the chosen people. The most costly slip: only positions of employees become participants; a contact put into the same list does not, but is given access to the event from outside.
**Not this:** a meeting that repeats -> `repeating-meeting.md`; replying or moving -> `answer-or-move-meeting.md`; a video room without a calendar event -> `../communications/meeting-room.md`; a task with a deadline is not a calendar event.

## Where
- "Календар" -> "Нова подія".
- API: `CreateCalendarEvent`; it does not create the video meeting that the web window adds.

## Who can
Needs the right "Об'єкти - Дії". Where "Обмін інформацією без обмежень" is off, people can be invited only where your position may send them information.

## Before you start
- Decide the calendar; `calendars-and-sharing.md`.
- "Зберегти" stays disabled until the subject, calendar, event type and dates are filled.
- There is no file field in this window: add files after saving, on the files tab of the event.

## Already filled in
- "Учасники події": your own selected position.
- The organizer, who alone changes and cancels the meeting from its card, is the position you create it from: a secretary creating it from their own position is the organizer, not the director. To make the director the organizer, choose their position at the top of the window (needs acting or referent assignment).
- Event type: the first one by alphabet, often not what you want. Check it.
- One reminder 15 minutes before, shown only if you are among the participants.

## Steps
1. Fill "Тема", start and end, or tick "Весь день".
2. Check calendar and event type; add place and description. "Місце проведення" offers the company's own list, such as "Переговорна кімната" (how to add a room -> `../directories/calendar-lists.md`); the choice only writes the place into the event.
3. Add "Учасники події". Departments, companies and mailing lists become their positions.
4. Look at the availability schedule: busy time shows even for events you cannot open. With more than 4 participants only 3 rows are shown until you expand "більше".
5. "Зберегти".
6. For a guest of the video meeting: on the event card, block "Онлайн-зустріч", press "Копіювати посилання" and send it; how a guest gets in -> `../communications/meeting-room.md`.
7. Later write to the participants (being late, a summary) in the tab "Події" of the event; its files are in "Файли".

## What it does not do
- Does not give participants access to your calendar.
- A contact does not become a participant: no calendar entry and nothing to accept or decline.
- A list with nobody who can be a participant is refused.
- Adding only an outside contact to an already saved event is refused: add them at creation, or send them a message from the event with them as recipient.

## What happens by itself and to others
- **Sends a message:** invited positions get the invitation at once.
- **Opens access:** a contact added to "Учасники події" gets guest access to the event.
- **Sends a message:** that contact, if an e-mail address is on the card, is mailed a link. A contact without one gets no link, so check the card first. A sender position not allowed to communicate with other companies is refused.
- The web window creates a Schrift video meeting for the new event. If that fails, an error appears with a retry button; the event itself is already saved.
- **Sends a message:** with Microsoft sync, saving also makes Microsoft e-mail its own invitations, outside contacts included, see `microsoft-sync.md`.

## Limits
- Access to the event is the base one; from the card a participant can answer but not manage it.
- The number of people invited to an event is not limited; its video meeting admits only so many, and the invitation does not warn about it -> `../communications/meeting-room.md`.

## Undo
Cancel the event from its menu; a cancellation made by mistake can be taken back only for a short time -> `answer-or-move-meeting.md`, "Undo". Cancelling sends participants no message: tell them yourself.

## Related
- usually next: `answer-or-move-meeting.md`
- reminders: `event-reminders.md`
