# What happens to signatures after a change

**Asks like:** поміняли файл чи залишаться підписи, после правки подписи слетели, чому підпис недійсний, можна виправити помилку в підписаному договорі, треба перепідписувати?
**In short:** Changing the files to sign - their set, names or versions - breaks every signature, visa, approval, confirmation and review mark in it. In an ordinary document nobody is asked again by itself.
**Not this:** editing a signed or registered document -> `../documents/edit-signed-or-registered.md`; cancel one signature -> `cancel-own-signature.md`.

## Where
Automatic on saving the change; the program warns first. The compare icon on a row shows what changed.

## Who can
Whoever can change the document. A registered one, or one signed by both companies, is closed until editing is opened and every signer allows it.

## Before you start
Decide whether the change can be made without breaking: additional files, the order of the files and most fields of the card do not break signatures.
- The subject and the description can be changed without losing signatures only while the document card is not among the signed files. To check: a signed card stands among the files to sign as "Картка документа, що підписується", and the program warns before saving. When it is signed, and in a document without files it always is, the change breaks them all.
- A file version only proposed for review changes nothing until it is accepted.

## Already filled in
none

## Steps
1. Make the change and confirm the warning.
2. Send the rows again, or switch "Автонаправлення" on: it then asks again for the broken signatures, visas and approvals itself, stage by stage (not a row whose deadline has passed: send that one by hand).

## What it does not do
- **Another way:** "Замінити файли для підписання на PDF" keeps simple signatures and approvals; qualified ones (КЕП) break. A ПТАХ conversion breaks simple ones too.
- A document received from another company is not re-checked automatically.

## What happens by itself and to others
- If the document card is signed too, a change of its open specification rows breaks them as well.
- The rows of signatures, visas, approvals and confirmations read "Підпис недійсний". A review row still reads "Підписаний", with a hint that the document changed: its mark no longer counts either.
- "Автонаправлення" of a draft switches off, unless only review marks or additional signatures were broken.
- With the company's stage control the system recalls rows already sent that stand after a broken signature.
- A broken review does not hold the signatures and is not asked again by itself.

## Limits
Versions count: a new version of a signed file with other content or name is a change.

## Undo
**Cannot be undone:** a broken signature does not come back, neither by undoing the text nor by restoring the old file version: sign again.

## Related
- `agree-text-first.md` - avoid it next time
- `../documents/edit-signed-or-registered.md`
