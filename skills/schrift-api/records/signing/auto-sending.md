# Let the document go to the next person by itself

**Asks like:** щоб само йшло далі після підпису, чому документ застряг і не йде директору, включить автонаправление, після відмови нічого не відправляється, хто відправив це контрагенту
**In short:** With "Автонаправлення" on, the next stage goes out when the previous one is signed, including to outside signers. It switches itself off on a refusal, a recall or broken signatures of the main route, and a person has to switch it on again.
**Not this:** send one row now -> `send-row-by-hand.md`; set the order -> `order-and-stages.md`.

## Where
Web app: the switch "Автонаправлення" in the card or creation form; the offer "Увімкнути автонаправлення?" after sending or signing. API: LaunchDocumentPlan, StopDocumentPlan, IsLaunchPlan in CreateDocument. A template has no switch: an automation rule can do it for a kind of document, once.

## Who can
In the card: the document owner or whoever may assign tasks to the owner; while "Вільна постановка задач" is on (the default) every position with access to the document whose role works with documents, the signing right not needed. In the creation form - a position with the right to sign documents.

## Before you start
The document is a draft, outside the trash, not blocked, and company automation is not stopped.

## Already filled in
Off when the creation form opens, except a copy of a document where it was on.

## Steps
1. Switch it on. The first waiting stage goes out at once; in the creation form - when the document is saved. Later stages go out in the background, so a short delay after a signature is normal.
2. After a failure remove the cause and switch it on again.

## What it does not do
- **Does not work when:** the row's exact deadline has passed: it is not sent though the switch stays on, and the next stages wait. Set a new date.
- Switching it off does not hold exchange rows: in a document already exchanged through Вчасно, and in incoming ПТАХ ones, those go by themselves when their turn comes.
- Switching it off does not stop anybody from sending a row by hand -> `send-row-by-hand.md`.

## What happens by itself and to others
- **Sends a message:** each signer gets a task; an outside contact an e-mail, if the contact card has one.
- It switches off on a refusal, "Відкликати", the automatic recall after a deadline, a change that breaks signatures of the main route (not a broken review mark alone), a signature row or an exchange that failed to send (a failed mailing row only shows its error), and a signature row added when its turn has already come. The owner sees "Автонаправлення для документа вимкнено".
- Switched on again, it re-sends the refused or recalled row to the same person: replace the signer first if that is wrong.
- Switching off keeps the sent tasks. "Скасувати заплановані задачі підписання?" - "Так" recalls them, "Ні" leaves them. After ticking not to be asked again, the question does not appear and nothing is recalled.

## Limits
Works only in a draft.

## Undo
Switch it off. What was already sent stays until recalled.

## Related
- `row-states-and-errors.md` - the row shows "Помилка"
