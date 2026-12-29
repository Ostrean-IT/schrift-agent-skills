# Write and send a letter

**Asks like:** написати листа з Шрифт, відповісти на лист, отправить письмо клиенту, лист не відправився, чому лист повернувся в чернетки, "Файл ще не сформований", "Відправник некоректний"
**In short:** A letter to anyone outside the company leaves Schrift at once and cannot be recalled. Check the recipients, the hidden copy and the sender address before "Відправити".
**Not this:** a message inside Schrift -> `../communications/write-message.md`; sharing a document -> `../documents/guest-link.md`.

## Where
- "Створити" -> "Email". On a letter the main button is "Відповісти всім"; the arrow beside it holds "Відповісти" (to one address) and "Перенаправити".
- To ask a colleague about a letter without writing to the client: "Поділитися" beside it sends an internal message. "Відповісти" under a message in "Події" is an internal answer too, not a letter.
- API: `CreateEMail` makes a draft, `UpdateEMail` changes it, `SendEMail` sends it; recipients are taken from the send request.

## Who can
Sending needs the right "Зовнішні комунікації"; creating the letter also needs "Об'єкти - Дії".

## Before you start
- A mailbox of your position that is switched on and not receive-only is required, otherwise: "Немає доступної поштової скриньки. Підключіть email або усуньте причину помилки та зніміть позначку помилки в налаштуваннях пошти." A mailbox with a sending error can still be chosen: a successful letter clears the error.
- The company needs at least one letter template, otherwise: "Створіть принаймні 1 шаблон email".

## Already filled in
- "Від": on a reply the address the letter came to; on a new letter the one used last. In the card of a draft the mailboxes of your other positions are offered too; choosing one makes that position the owner of the letter.
- The text holds your signature or the template text. Drafts are kept in the browser as you type.
- "Відповісти" goes to the sender, or to the reply address the sender set, which can differ from the sender shown.
- "Відповісти всім" on an incoming letter puts the sender in "Одержувачі" and all other addressees in "Копія". On your own sent letter it repeats the same lists, the hidden copy included. A deactivated contact of a person is left out without a warning. "Відповісти" on your own sent letter leaves "Одержувачі" empty.
- "Перенаправити" starts with no recipients and takes the subject, the text and the main files of the letter.

## Steps
1. Choose "Від" and fill "Одержувачі", "Копія", "Прихована копія".
2. Write the text and add files.
3. Check "Доступ у SCHRIFT": watchers of the template are already there; add or remove colleagues who should see the letter.
4. **Sends a message:** press "Відправити", or "Зберегти як чернетку".

## What it does not do
- Does not prove delivery: no error does not mean the letter was read or missed spam. "Деталі" of the sending event show when each addressee opened it; a blank date proves nothing (`../communications/was-it-read.md`).
- Does not check unsubscriptions for a letter sent by hand.

## What happens by itself and to others
- If all recipients are company employees, the letter stays inside Schrift and nothing goes to mail. A typed address that is the sign-in or contact e-mail of an employee counts as that employee, so their private mailbox gets nothing. The form warns with "Внутрішнє повідомлення: лист залишиться всередині Шрифт і не буде надісланий на зовнішні поштові сервери".
- When the mail server refuses, an error "Помилка доставки" appears and the letter returns to drafts, even if only one recipient failed.
- **Sends a message:** sending again after an error goes to all of them, including those who already got it.
- In an encrypted company a letter without an own mailbox is not sent and returns to drafts.

## Limits
- "Файл ще не сформований": the content of a main file of the letter is still being created. Nothing was sent; press "Відправити" again in a few seconds.
- "Відправник некоректний": the mailbox in "Від" is switched off or does not belong to the position the letter is sent from, or this position has none. Nothing was sent: choose a working mailbox in "Від", or connect one (`own-mailbox.md`).
- Attachments together up to 100 MB, otherwise "Вкладення разом … МБ" and nothing is sent.

## Undo
A sent letter cannot be taken back. A draft can be changed or deleted. Deleting a sent letter removes it only in Schrift, the recipient keeps it, and usually only a letter no colleague has access to can be deleted -> `delete-letter.md`.

## Related
- `delete-letter.md` - delete or restore a letter
- `own-mailbox.md`
- `letter-to-document.md`
