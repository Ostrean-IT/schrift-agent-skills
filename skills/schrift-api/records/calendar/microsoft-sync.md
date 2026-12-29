# Synchronise the calendar with Outlook

**Asks like:** підключити Outlook календар, синхронізація з Teams, скасована зустріч лишилася в Outlook, подключить календарь Microsoft, чому зустріч не з'явилась у гостей
**In short:** A Schrift calendar is linked to a Microsoft calendar so meetings copy between them. The most costly slip: assuming that cancelling a meeting in Schrift removes it from Outlook; a whole-event cancel does not.
**Not this:** sharing a calendar with colleagues -> `calendars-and-sharing.md`; company e-mail setup is separate.

## Where
- "Календар" -> "Зовнішні календарі".
- API: look for the operation in the OpenAPI file.

## Who can
You connect your own Microsoft account to a calendar for your own position. In a company with encryption it is refused: "У компанії з шифруванням не можна підключати зовнішні календарі.", and older links stop working silently. Only Microsoft can be connected, not Google.

## Before you start
Know which direction you want; a read-only Microsoft calendar can only be imported from.

## Already filled in
Direction "Обидва напрямки". The other two are "Зовнішній календар → Шрифт" and "Шрифт → Зовнішній календар".

## Steps
1. Open "Зовнішні календарі", press "Підключити новий акаунт", then "Додати календар". If access is not granted, the Microsoft 365 administrator of your company may have to approve the app first; then connect again.
2. Choose the Microsoft calendar, the Schrift calendar and the direction.
3. To stop, press "Відключити".

## What it does not do
- Tasks and deadlines are not copied, only calendar events.
- Cancelling a whole meeting in Schrift leaves it in Outlook and Teams: delete it there too. Changing the meeting (an end date of the series included), cancelling one date, or deleting the event in Schrift does go out; once others have acted on the event (answered, for example), only a super administrator acting as such can delete it.
- Accepting or declining is not sent back.
- **Does not work when:** the meeting was made in Schrift before the connection: it does not go out by itself, only after its next change, and only if it ended no more than about 30 days ago.
- Meetings made while the account asked for "Перепідключити" are not sent on reconnecting: only a later change by the organizer sends one.

## What happens by itself and to others
- **Sends a message:** participants of the meeting, contacts included, go to the Microsoft event as guests, and Microsoft itself e-mails them the invitation; the guest list is not hidden, so guests can see each other's addresses.
- Meetings already in Microsoft are copied into Schrift, from about 30 days back to a year ahead.
- **Cannot be undone:** deleting a meeting in Microsoft from the organizer's calendar deletes it in Schrift, unless the direction is Schrift to external only. A guest removing their own copy of a meeting made in Schrift does not delete it.
- If the description, place, time zone or repetition is changed in Microsoft, the description in Schrift is replaced and edits made to it in Schrift are lost.
- Imported meetings run your automation rules.
- A meeting goes out only through the organizer's link for the calendar it lies in. In a Teams calendar every new one also becomes a Teams meeting (this cannot be switched off for one event). One with a Schrift video room, as every one made on the web, gets its guest link added to its text.
- If even one participant (colleague or contact) has no address to send to, a new copy is made with no guests at all, silently.

## Limits
A disabled company pauses synchronisation.

## Undo
"Відключити" removes the link at once, without a question (the account stays connected); unlinking the account removes its links on all your positions but does not revoke permission at Microsoft. Copies already made stay. Ending an assignment does not remove the link: the person presses "Відключити" before leaving.

## Related
- the meetings themselves: `schedule-meeting.md`, `answer-or-move-meeting.md`
