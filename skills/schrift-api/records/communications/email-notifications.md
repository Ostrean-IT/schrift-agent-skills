# E-mail notifications about events and tasks

**Asks like:** чому не приходять листи на пошту, як вимкнути email повідомлення, не приходит письмо о новых событиях, лист про задачі на сьогодні, надто багато листів
**In short:** Each person chooses digest letters for unread events and today's tasks. The most costly slip: expecting a letter for every event, or one for a message sent without a notification.
**Not this:** phone signals -> `push-and-live-signals.md`; sending e-mail to clients is the mail section; account and security letters are not switched off here.

## Where
- Your position name at the top -> "Профіль співробітника" -> "Email сповіщення".
- API: look for the operation in the OpenAPI file.

## Who can
Each person for themselves, separately in each company.

## Before you start
Check language and time zone of the account: without them no digest is sent.

## Already filled in
New events: "один раз на годину". Tasks letter: off.

## Steps
1. Open the tab.
2. For "якщо я був неактивний у системі, про нові вхідні події" choose "один раз на годину", "один раз на 4 години", or untick.
3. For "про контрольні задачі на сьогодні" tick and choose an hour 09:00-18:00.

## What it does not do
- The letter gives the number of events, not their text.
- It does not affect push on the phone.
- System notifications alone send nothing.

## What happens by itself and to others
- **Sends a message:** the events letter comes when events stay unread longer than the chosen time, and again only for newer ones.
- The tasks letter counts tasks due by the end of today, overdue included, and repeats daily while overdue; only for someone who was active in the company during the last day, so a person on holiday gets none.
- Missing a letter: the event was read on web or phone, was sent without notification, or the letter is in spam.

## Limits
none

## Undo
Change the setting back.

## Related
- `notify-or-silent.md`
- a reminder for one task on an exact day is set in the task
