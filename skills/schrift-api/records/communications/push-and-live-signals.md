# Phone push and signals in the web app

**Asks like:** не приходять пуші на телефон, чому не прийшло сповіщення, вимкнути всплывающие окна, хто зараз онлайн, «Остання активність» неправильна
**In short:** New events reach a phone with the app and show as pop-ups in an open browser tab. The most costly slip: assuming a browser alerts you of new messages when Schrift is closed.
**Not this:** letters -> `email-notifications.md`; turning signals on per recipient -> `notify-or-silent.md`.

## Where
- Phone: the Schrift app and the phone's notification settings.
- Web: counter by the section, pop-up, mark on the tab icon; employee card for online status.
- API: look for the operation in the OpenAPI file.

## Who can
Everybody who is logged in.

## Before you start
Ask: is the app installed and logged in with the right person?

## Already filled in
Push is on unless switched off in the phone's settings for the app; browser notifications, in the browser settings. The number on the app icon is the count of unread events, according to the help center.

## Steps
1. Check the event is unread in "Комунікації"; if not, it was already read somewhere or was sent without notification.
2. Check the app login and phone settings.
3. Log out and in again: the phone is registered anew.

## What it does not do
- No push for your own actions, silent events, system notifications or an edited message, or after logout (also when ended from another device), or on a phone where another person logged in later.
- A phone stops getting push about 2 months after the last registration of the app, until the next login.
- The browser's own system notifications are used only for reminders, incoming calls and an e-mail that failed to send.

## What happens by itself and to others
- **Sends a message:** acting persons and referents of a position get its push too.
- 2 to 5 new events come one by one, more than 5 as one.
- A bell on the position menu means unread events on another of your positions that is not selected now.
- A web pop-up stays 15 seconds with "Відкрити"; it is not shown when the events already appear on screen.
- A delayed reminder push is cancelled when the reminder is removed or changed, the meeting is cancelled or declined, or the event, task or document is deleted; reading does not cancel it.
- "Востаннє в мережі" on the card of a person ("Остання активність" in the list of employees) is the moment the person last came online, not their last action or exit; it is shown for outside contacts with an account too, and they see yours. "Скоро повернуся" is shown both for away and offline.

## Limits
none

## Undo
none

## Related
- `reactions-and-notifications.md` - the smiley panel in the main menu
- `email-notifications.md`
- `was-it-read.md`
