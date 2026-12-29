# Register a document (official number and date)

**Asks like:** як зареєструвати договір, присвоить номер и дату документу, немає кнопки "Зареєструвати", кнопка реєстрації неактивна, чому документ підписаний, але без номера
**In short:** Registration gives the document its final number and date from a journal. It starts the mailing at once: recipients get letters and tasks without another click.
**Not this:** only hold a number beforehand -> `reserve-number.md`; choose who does it -> `who-registers.md`; take it back -> `undo-registration.md`.

## Where
- Card header "Зареєструвати", also "Зареєструвати документ" in the document menu and in the registration task. The window "Зареєструвати документ" holds "Журнал реєстрації", "Номер", "Дата реєстрації".
- API: `RegisterDocument`. A key "for AI" is refused when the registration would send the document to a person outside the company or to SEV OVV, until the key setting "Дозволити ШІ незворотні дії" is on.

## Who can
The position that holds the registration task; without a task, the owner. The position needs the registration right in the journal -> `journals.md`. While the task is with another position, the owner does not see the button.

## Before you start
- The status is "Реєстрація": everyone in the route has finished and there is at least one signature or seal; reviews and approvals alone are not enough (an incoming document needs no signatures).
- The document has a type, automation rules have finished, mandatory fields are filled, nothing in the mailing is broken.
- A document exchanged with a partner company and created on their side waits until the partner registers or signs it: "Документ ще не зареєстрований контрагентом і може бути змінений, тому реєстрація ще не доступна для вас".
- Check the list in the mailing before pressing.
- **Does not work when:** registration is "Автоматично" and the document itself has no journal: it is not registered, its history shows "Автореєстрація документа не вдалася", and it is registered by hand.

## Already filled in
- "Номер за журналом на обрану дату реєстрації" is on and shows the next number; with a reserved number it is off. A journal that forbids manual numbers has no such checkbox and the number cannot be typed.
- The only journal available is chosen by itself.

## Steps
1. Press "Зареєструвати".
2. Choose the journal, check number and date, confirm. With a reserve made for another day you are asked "Залишити поточний" or "Вибрати інший".

## What it does not do
- The number shown is not held: if someone registers earlier, it goes to them.
- A blocked document is not registered: lift the block first -> `../documents/document-is-blocked.md`.

## What happens by itself and to others
- **Sends a message:** the mailing rows start at once.
- The status becomes "Зареєстровано", the registration task closes, the custom status is cleared, the QR code stamp appears where configured.
- If a mailing row cannot start, the whole registration is rolled back; the message names the reason, fix the row and press again.
- After registration subject, description, files to sign, attributes, type and registration settings are closed; messages, tasks, links and mailing stay open. The main route takes no new rows; a late signature goes under "Додаткові підписи" (`undo-registration.md`). The amount and validity period can still be changed with the right "Особливі права в документах" -> `../documents/amounts-and-validity-dates.md`.

## Limits
- The date is from the last signature (incoming: the sender's date) to the end of today, unless the company setting "Дозволити встановлення будь-якої дати та номера реєстрації документа" is on.
- In the mode "Автоматично" without a reserved number, while that setting is on, the date is that of the last signature; with the setting off it is the moment of registration.
- "Номер вже зайнятий. Наступний доступний": take the offered one. A number of a document in the trash counts as free.
- "Немає права реєстрації документів у жодному журналі, призначеному для цього типу документів.": the position needs a journal right.
- "Заповніть обов'язкові атрибути для реєстрації документа": fill them first.

## Undo
`undo-registration.md`: the mailing already sent is not recalled.

## Related
- `number-format.md`
- `../documents/send-after-registration.md`
