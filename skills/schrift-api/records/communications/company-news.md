# Publish company news

**Asks like:** зробити оголошення для всіх співробітників, корпоративні новини, объявление для отдела, хто прочитав новину, як зробити канал новин
**In short:** There is no separate news feature: news is a chat with the chosen staff. The most costly slip: assuming it reaches people who have not joined the company yet.
**Not this:** a document for acquaintance with signature is a document flow; mailing outside the company is marketing mail; personal talk -> `chats.md`.

## Where
- A chat: `chats.md`.
- API: `SendDocumentMessage` to the chat.

## Who can
Whoever can create the chat and write in it.

## Before you start
Choose participants: the whole company, a department or a team.

## Already filled in
none

## Steps
1. Create a chat with the needed people, with a topic such as company news.
2. Write the news; format the text (bold, lists, colours) and add links, images or video.
3. Press "ⓘ" on the message later to see who read it.

## What it does not do
- **It does not reach** people who have not accepted the invitation: tell them another way.
- It is not a read-only channel: participants can reply.
- People who join the company or a department later are not added to the chat by themselves: add them.

## What happens by itself and to others
- **Sends a message:** participants with notification get a signal; a mass send asks to confirm from 5 people.
- Text can be edited later within the company term (no term for a position with the change right "Загальні налаштування" (by default only the owner), or when the limit is off), and becomes unread again.
- The star "Обрані" helps each reader keep important items.

## Limits
none

## Undo
Edit or delete within the term: `change-or-delete-message.md`; what was read stays read.

## Related
- `was-it-read.md`
- `notify-or-silent.md`
