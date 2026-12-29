# Refuse registration or take the registration task back

**Asks like:** секретар не хоче реєструвати, як відмовити в реєстрації, забрать задачу регистрации обратно, хочу виправити документ, поки його не зареєстрували
**In short:** The registrar refuses a task; the one who controls it (usually the owner) takes it back. Either way the document stays signed and unregistered.
**Not this:** cancel a registration already made -> `undo-registration.md`; reject the document itself, or refuse to sign it (the signer's button is also "Відмовити") -> `../documents/reject-document.md`.

## Where
- Registrar: button "Відмовити" in the card (menu item "Відмовити в реєстрації").
- Controller: "Скасувати" in the registration block (menu "Скасувати задачу реєстрації").

## Who can
- "Відмовити": the position that received the task. Not shown to an owner who registers their own document: they correct it or reject the document.
- "Скасувати": the one who controls the task.

## Before you start
There must be an open registration task; after registration, refusal or cancellation there is nothing to act on. With the control of the task switched off these actions are unavailable.

## Already filled in
In the owner's own mode the cancel action goes at once without a window; otherwise a window with a comment opens.

## Steps
1. Press the button.
2. Write the reason and confirm.

## What it does not do
Does not remove signatures or the number reserve, and does not change the mode. It is not a way to reopen the text: changing a file to sign now makes the signatures invalid -> `../documents/edit-signed-or-registered.md`, `../files/files-to-sign.md`.

## What happens by itself and to others
- Cancelling returns the registration row of the mailing to not started; a refusal marks it refused and goes to the controller of the task.
- To continue: choose the executor in the block and press "Надіслати", or change the mode -> `who-registers.md`.
- The one who refused or cancelled can remove that entry in "Події" ("Видалити подію"): the task comes back. Once others see the entry, the company time limit (24 hours by default) applies, except for a position that may change "Загальні налаштування" (by default only the owner of the company).

## Limits
none

## Undo
Send the task again with "Надіслати", or remove the entry with "Видалити подію" (see above).

## Related
- `who-registers.md`
- `register-document.md`
