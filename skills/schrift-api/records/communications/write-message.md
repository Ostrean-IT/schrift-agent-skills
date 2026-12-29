# Write a message or a note on an object

**Asks like:** написати повідомлення по документу, залишити нотатку тільки для себе, отправить сообщение по задаче, відповісти на коментар, переслати повідомлення, надіслати пізніше, отложить отправку, как отменить запланированное сообщение
**In short:** A message is written in the "Події" of a document, task or chat. The most costly slip: the recipient panel starts hidden, and the message then goes to the whole working group, outside participants included. It can also be sent later ("Надіслати пізніше"); once sent it is an ordinary message.
**Not this:** who receives it -> `message-recipients.md`; signal or quiet -> `notify-or-silent.md`; opening access without text is a different action; e-mail -> the mail section.

## Where
- The panel at the bottom of the object's "Події", or "Надіслати повідомлення".
- Reply: "Відповісти" or "Цитувати" on an event; forward: "Переслати".
- Later: the arrow beside the send button, "Надіслати пізніше". Waiting messages are cards at the bottom of the object's "Події".
- API: `SendDocumentMessage`, `SendTaskMessage`, `SendEventMessage`; notes `AddDocumentNote`, `AddTaskNote`, `AddEventNote`.

## Who can
Whoever can see the object and has the change right "Об'єкти - Дії". Writing to an outside contact needs your position's right to communicate outside the company.

## Before you start
Look at who receives it: `message-recipients.md`.

## Already filled in
Recipients are hidden. A reply or quote takes the recipients of the original event, without your own, vacant and inactive positions; "Робоча група" only if the original was open to it.

## Steps
1. Open the object and type; add files or formatting. A message may be files only.
2. To write to particular people press "Вибрати одержувачів" first and choose.
3. To keep a private note press "Вибрати одержувачів" and leave the field empty, without "Робоча група"; it belongs to your position, so its acting person, referent or a later holder reads it too. With recipients hidden there is no private note.
4. Send (Ctrl or Cmd+Enter by default). To send with Enter, press the gear on the panel: "Enter (Shift + Enter - новий рядок)"; it is remembered in this browser only.
5. To send later press the arrow first: "Через 15 хвилин", "Через годину", "Завтра вранці" (9:00) or "Обрати дату й час" (from one minute to one year ahead). Then press "Запланувати"; while a time is chosen, the send shortcut schedules too. On the card: "Змінити" (text, files, recipients, time), "Надіслати зараз", "Видалити".

## What it does not do
- A long text, over 1500 characters or 20 lines, is sent as a file.
- Scheduling is not offered in a chat that is not started yet, in the chat of a call, or for an e-mail. A private note, a quote with files, recipients who all have the bell off, a deadline, a reminder or a new version of an existing file cannot be scheduled.
- Drafts keep only the text, not files or recipients, in this browser, for 30 days after the last change; after a lost connection check "Події" before sending again.
- The web cannot mark up a picture before sending; the phone and desktop apps can, for example "Приховати особисті дані" (a solid box, not removable by the recipient according to the help center).

## What happens by itself and to others
- Until it is sent, a scheduled message is seen only by your position (so also its acting person, referent or a later holder, who can change, send or delete it) and by a super administrator; "Робоча група" means its members at the moment of sending.
- **Sends a message:** a scheduled message goes out in the name of whoever saved it last, even if that person has since been blocked or has left the position. Whoever presses "Надіслати зараз" sends it at once.
- A scheduled message is removed unsent, with no notice, if your position loses access to it (removed from the working group, access closed), or when the document or task is deleted.
- If it cannot be sent (for example no recipient is active any more, or it is later than the company allows, 24 hours by default), your position gets a notification, the card shows "Не надіслано" with the reason, and it waits until you change it, send it or delete it.
- **Sends a message:** with recipients hidden the message reaches the whole working group with a notification, including outside contacts and agents who have access.
- **Opens access:** a chosen colleague outside the working group gets access to the events and files the group sees.
- "@" in the text adds the person to the recipients.
- **Sends a message:** a contact without a Schrift account who receives the message is e-mailed a link to the object, if an e-mail address is on their card.

## Limits
If 5 or more people will be notified, the message panel asks to confirm and for the same object does not ask again for 5 minutes; the window "Надіслати повідомлення" only shows a warning and does not stop the sending.

## Undo
Before it is sent: "Видалити" on the card ("Видалити заплановане повідомлення? Його не буде надіслано."). After sending, edit or delete within the company term: `change-or-delete-message.md`. An e-mail already delivered stays.

## Related
- usually next: `was-it-read.md`
- `text-editor.md` - saved phrases, links, voice, video
- files into an object: the "Файли" tab of the object
