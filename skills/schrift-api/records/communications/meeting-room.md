# Hold a meeting by Room ID or guest link

**Asks like:** створити конференцію, запросити клієнта на відеозустріч без реєстрації, гость не может войти, кто впускает гостей, чому посилання не працює
**In short:** A meeting room people join themselves. The most costly slip: a guest cannot get in unless an allowed employee is already in the room to admit them.
**Not this:** ringing someone -> `calls.md`; an event with a date -> `../calendar/schedule-meeting.md`.

## Where
- Web: "Створити" -> "Дзвінок" -> "Запросити на зустріч" or "Підключитися за посиланням". Mobile and desktop: "Створити Room ID", "Підключитися з Room ID".
- API: look for the operation in the OpenAPI file.

## Who can
An employee creates; only an employee of the meeting's company already in the room, whose position may communicate outside the company, can admit a guest. An employee of another company with no position that may communicate outside the company enters with "Увійти як гість"; employees of your own company need no such right to join.

## Before you start
Make sure such a person will be there, ideally the creator. The phone and desktop apps offer "Перевірити камеру та звук" before joining; at "Немає доступу до пристрою" allow the camera and microphone in the device settings and close other programs that use them.

## Already filled in
Other companies' employees wait for admission; any employee of your company with the right to communicate outside the company may admit. The settings "Впускає лише організатор" and "Співробітники інших компаній входять без очікування" are off.

## Steps
1. Create the meeting and copy the link.
2. Send it to the people.
3. A guest needs no account: opens the link in a browser, enters a name, presses "Надіслати запит на вхід" and waits.
4. In the room press "Допустити" or "Відхилити" for each waiting guest.
5. Change the settings if needed (only the creator, or for a meeting tied to a calendar event only the organizer of the event; in web and desktop).

## What it does not do
- A Room ID is not a pass: guests still wait.
- "Співробітники інших компаній входять без очікування" does not help a client without a Schrift account: such a guest always waits to be admitted.
- With "Впускає лише організатор" only the creator (for a calendar event, its organizer) can admit, and needs the right to communicate outside the company too, so that person must be in the room.
- Creating a meeting rings nobody and sends nothing; you pass the link yourself.

## What happens by itself and to others
- **Opens access:** turning on direct entry lets in all waiting employees of other companies at once, if the position of the creator (for a calendar event, its organizer) may communicate outside the company; otherwise they keep waiting to be admitted.
- A meeting tied to a calendar event lasts until 30 days after the event; cancelling or deleting the event closes entry to it.
- Guests can share their screen.
- When no employee of any company is left (left or removed; a dropped connection does not count), the meeting ends for the guests. While nobody in the room can admit, a guest sees "Очікуйте організатора - він ще не приєднався до зустрічі."

## Limits
Room ID works 30 days from creation, but for a meeting tied to a calendar event until 30 days after the event (no end for an endless series); up to 200 of your own open meetings; up to 500 employees and 10 guests; the next guest is not admitted until one leaves.

While the company of the meeting is blocked for non-payment, nobody can enter; after 30 days of the block the guest link does not open either (not in a company with encryption). A meeting already going is not cut off. After the payment the same link works again, within about 10 minutes (`../company/renewal-and-debt.md`).
**Not on production yet:** this ban. Today meetings work in such a company.

## Undo
The link of a meeting tied to a calendar event stops working when the whole event is cancelled or deleted; the link of any other meeting cannot be taken back. Removing a guest makes them ask to be admitted again. To keep out an employee of another company, remove them and leave direct entry off. An employee of your own company can return with the same link.

## Related
- `calls.md`
- `../calendar/schedule-meeting.md`
