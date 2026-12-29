# A document is blocked and cannot go further

**Asks like:** документ заблоковано, не можу відправити на підпис, немає кнопки "Зареєструвати", как разблокировать документ, "Документ заблоковано за правилом або вручну", документ тимчасово заблоковано, "Дію не виконано: зараз виконується інша операція з цими даними"
**In short:** A block stops the route and hides the action buttons. A block set by a working rule cannot be lifted in the web app, even by an administrator.
**Not this:** signatures broken by a change -> `edit-signed-or-registered.md`.

## Where
- The banner on the document: "Розблокувати", "Оновити". "Оновити" runs the rules again (seen by the owner and whoever may assign tasks to them).
- API: `OpenDocumentBlocking`, `CloseDocumentBlocking`; the web menu has no item that sets a block.

## Who can
- For a block that is not from a working rule: the block's controller, or its executor if they may assign tasks to the controller.
- When automation is stopped in this document, also a position in its work group with "Особливі права в документах", and then a rule's block can be lifted too.
- A person working in super-administrator mode can lift a block that is not from a working rule.

## Before you start
Read the reason in the banner.

## Already filled in
none

## Steps
"Дію не виконано: зараз виконується інша операція з цими даними. …" is not this block: Schrift is still finishing another action on the same object, most often a signature exchanged with a partner company. Nothing has to be unblocked: refresh the page after a minute and repeat only if the action is not done yet. The steps below are for a real block.

1. If a rule holds it: do what the rule waits for (fill the field, attach the file), then "Оновити".
2. Otherwise the person named above presses "Розблокувати".
3. To stop the rules instead: "Деталі" -> "Додатково" -> "Автоматичне використання правил автоматизації". That is open to the owner and whoever may assign tasks to the owner, and to a position with "Особливі права в документах". With the company setting "Увімкнути контроль етапів та правил" stopping the rules needs the right "Особливі права в документах".

## What it does not do
The content can still be edited while blocked.

## What happens by itself and to others
After the block is lifted, sending continues by itself only if automatic sending is on; otherwise send the rows by hand. While stopped, rules do not change signers and do not reapply.

## Limits
To require that a certain person approves before others sign, use `../signing/mandatory-approver.md` and `../signing/order-and-stages.md`.

## Undo
A lifted block does not come back by itself unless a rule sets it again because its condition still holds; the web menu has no item to set it, the API has `OpenDocumentBlocking`.

## Related
- `../automation/stop-rules.md`
- `../automation/why-rule-did-not-work.md`
