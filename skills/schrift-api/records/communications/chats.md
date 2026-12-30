# Chats and "Нотатки для себе"

**Asks like:** створити чат, написати колезі особисто, видалити чат, переименовать групповой чат, чому новое повідомлення потрапило у старий чат, замітки для себе, перенести потрібний чат на перше місце, змінити порядок чатів
**In short:** A chat is a conversation with fixed participants outside a document. The most costly slip: if you give no topic, the web app reuses a chat that already has exactly the same people, so the message lands in the old one (for a group that may be a chat with its own topic).
**Not this:** discussing a document -> `write-message.md`; company announcements -> `company-news.md`; calls -> `calls.md`.

## Where
- "Створити" -> "Чат"; a person in the left list of "Комунікації" ("Чат ще не розпочався"). Phone, according to the help center: "Комунікації" -> "Створити чат".
- API: look for the operation in the OpenAPI file.

## Who can
Employees with the change right "Об'єкти - Дії"; contacts of counterparties can be participants if your position may communicate outside the company.

## Before you start
Invited people who have not accepted the company invitation see nothing.

## Already filled in
An empty topic makes the participants' names the title.

## Steps
1. Choose participants and, if wanted, a topic.
2. Write the first message.
3. Rename from the chat header (click the title), change the picture by clicking the picture there: the name is changed by whoever manages the chat (first of all its owner), not by every participant; the picture ("Змінити аватарку чату") in web is offered only for a group chat with a topic and more than two people, and any participant may change it (in a chat that came from a partner company, only whoever may edit it): PNG or JPEG, "Прибрати аватарку" removes it.
4. To add people to a group chat: press the participants in the chat header, "Налаштування доступу" -> "Відкрити доступ", or name them as recipients of a message.
5. For separate notes of your own by topic, create a chat with a topic and no participants, as many as you need; colleagues can be added later.

## What it does not do
- Nobody can be added to a personal chat or to "Нотатки для себе"; create a new chat. Nor can a personal chat be renamed ("Тему особистого чату змінити не можна"): for a named one create a chat with a topic.
- "Нотатки для себе" belongs to your position, one per position: its acting person, referent or a later holder can read it, `../people/personal-chats-on-staff-change.md`.
- To remove someone from a group chat, open their card in the chat and press "Закрити доступ" (the chat's owner can; grey when you may not): the position loses the chat (the same person may still read it through another participating position, or as acting or referent of one).
- To leave yourself: "Вийти з робочої групи" in the chat menu, when offered; you lose the chat, the others keep it.
- When an employee leaves or moves, the chat stays with the position -> `../people/personal-chats-on-staff-change.md`.

## What happens by itself and to others
- **Sends a message:** participants are notified of messages, outside contacts included.
- **Opens access:** someone added later gets access to what the group sees.
- **Opens access:** a contact without a Schrift account gets guest access to the chat and, if an e-mail address is on the card, a letter with a link.
- The list goes by the latest events. To keep chats on top in your own order, pin them and drag the pinned ones -> `clear-unread.md`; "Нотатки для себе" can be pinned too.

## Limits
Deleting a chat is in its card menu (...), offered to its owner only while nobody else has written or acted in it, the chat is not shared with another company, and, once others have access, within the company term for changes (no term for a position with the change right "Загальні налаштування" (by default only the owner)). Deleting removes it for all participants.
**Another way:** a super administrator can delete a chat these conditions do not let the owner delete, except one shared with another company; "Комунікації" is empty in that mode, so open the chat by its link -> `../people/superadmin-mode.md`.

## Undo
A deleted chat is under "Видалено" for about 30 days, then it is erased for good by itself; until then "Відновити" returns it.
**Cannot be undone:** "Видалити назавжди".

## Related
- `clear-unread.md`
- `message-recipients.md`
