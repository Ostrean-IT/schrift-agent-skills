# Spam and blocked senders

**Asks like:** листи партнера йдуть у спам, заблокувати відправника, убрать из спама, куди подівся лист, чистить спам для всей компании, хто заблокував відправника
**In short:** Marking and blocking are shared by the whole company, and letters in spam are deleted by themselves about 30 days after marking. Returning one letter does not unblock its sender.
**Not this:** letters do not arrive at all -> `receive-letters.md`; marketing mail -> `unsubscribe.md`.

## Where
- A letter card: "В спам"; actions menu: "Це спам", and "Це не спам" for a letter in spam.
- List of blocked senders: hover over the folder "Спам" -> settings icon -> "Заблоковані відправники".
- Who changed the list and when: the tab "Історія змін" in the same window.
- Threshold: company integrations, "Індекс спаму, вище якого електронні листи поміщаються в папку «Спам»".
- API: `ListSpamRules`, `CreateSpamRule`, `UpdateSpamRule`, `UpdateSpamRuleActive`, `DeleteSpamRule`, `MarkEMailAsSpam`, `MarkEMailAsNotSpam`, `UpdateMaxSpamRatio`.

## Who can
Marking needs "Об'єкти - Дії" and "Зовнішні комунікації"; the list of senders needs "Зовнішні комунікації", the threshold "Налаштування інтеграцій".

## Before you start
**Does not work when:** the letter is not incoming or you may not change it. For a known sender only the button "В спам" is hidden: use "Це спам" in the actions menu. Senders who are a colleague, a person or a counterparty contact are not marked by themselves.

## Already filled in
The window "Перенести до спаму?" offers "Додати відправника у спам-фільтр"; the threshold is 6 by default.

## Steps
1. Press "В спам"; tick the box if future letters should go there too.
2. Keep the full address to block only this sender. Any other text, such as a domain, blocks every address containing it.
3. Press "Перенести".

## What it does not do
- Blocking a sender does not stop their letters coming: they still arrive, straight into "Спам".
- "Це не спам" returns one letter; the sender stays blocked until removed from "Заблоковані відправники". Read marks are not restored.
- Removing or switching off a rule does not return letters already marked.
- A new rule acts only on letters that arrive later: earlier letters of that sender stay where they are; mark them one by one.

## What happens by itself and to others
- Spam leaves lists, counters, notifications and reports; it shows under the filter "Спам".
- A sender who is in an active counterparty contact is not marked by the rule; the window warns about it. To filter them, deactivate the contact.
- A rule works for all company mailboxes.

## Limits
Spam is deleted by itself more than 30 days after marking; the window of marking does not say this. The letter then lies in the trash and is erased for good about 30 days later. Return needed letters earlier.

## Undo
"Це не спам" for the letter and removal of the sender from the list; a letter already in the trash is restored from there -> `../documents/restore-or-delete-for-good.md`; one erased from the trash cannot be brought back.

## Related
- `delete-letter.md` - delete or restore a letter
- `receive-letters.md`
- `../partners/counterparty-contacts.md` - trusted addresses
