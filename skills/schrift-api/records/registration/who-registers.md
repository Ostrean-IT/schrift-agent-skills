# Choose who registers: owner, another position, or automatically

**Asks like:** хто має реєструвати, передати реєстрацію секретарю, чтобы регистрировалось само после подписи, документ не реєструється, як повернути задачу реєстрації, "Посаду … деактивовано"
**In short:** The mode decides who gets the registration task after the last signature. While the registration task is running, another mode needs that task cancelled first, so check who holds it; "Автоматично" on a signed document keeps the task and registers.
**Not this:** register now -> `register-document.md`; take back or refuse a task -> `refuse-registration.md`.

## Where
- Tab "Деталі", block "Реєстрація": "Власник документа", "Іншою посадою" (field "Виконавець"), "Автоматично", and "Журнал реєстрації".
- Set for new documents by the template, or by an automation rule -> `../automation/rule-registers.md`.
- API: `UpdateDocumentRegistrationMode`. A key "for AI" is refused automatic registration that would send the document to a person outside the company or to SEV OVV, until the key setting "Дозволити ШІ незворотні дії" is on.

## Who can
The owner of the document and whoever may assign tasks to the owner; only while the document is not registered. Others see the value as text.

## Before you start
While the registration task is active, the list offers only the current value and "Автоматично": to pick another, first press "Скасувати" in the block. The journal field is then locked except in "Автоматично".

## Already filled in
From the template. "Власник документа" is always offered; "Іншою посадою" when there are positions allowed to register; "Автоматично" only when there is a journal to use.

## Steps
1. Read who holds the registration task now.
2. Choose the mode; for "Іншою посадою" choose the executor; for "Автоматично" the journal is mandatory.
3. For a document already signed and set to another position, press "Надіслати"; before signing the task goes by itself after the last signature.

## What it does not do
- The journal chosen in other modes is only a preset: the registrar may pick another.
- "Автоматично" is one attempt: after a failure it switches off.

## What happens by itself and to others
- Through the API, changing the mode or the registrar itself cancels the active registration task, if there is one, and choosing the old mode again does not bring it back; before the last signature there is none, and the mode can be freely changed back. Once a new task is sent, only the position that received it registers; while no task is active the owner still can. (Exception: "Автоматично" on a document already signed keeps the task and registers.)
- "Автоматично" on a signed document asks "Зареєструвати документ автоматично?" and registers at once.
- **Does not work when:** the way is "Автоматично" and the journal is missing, archived or not meant for this direction, a mandatory field is empty or a mailing row is broken: the history gets "Автореєстрація документа не вдалася", the owner is notified, register by hand.
- With automation processes of the company stopped, automatic registration waits.

## Limits
"Посаду … деактивовано" when choosing the registrar or sending the task: the position is switched off, or it exists only in the official (legal) structure, though the text does not say so. Choose another position in "Іншою посадою", or have this one activated.

## Undo
Choose the previous mode again; this does not restore a cancelled task, send it anew.

## Related
- `journals.md`
- usual next: `register-document.md`
