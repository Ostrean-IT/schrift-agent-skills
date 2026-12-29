# Everyone signs their own copy

**Asks like:** щоб кожен співробітник підписав свій примірник наказу, ознайомлення під підпис для групи, каждому отдельную копию на подпись, спільне чи групове, додати ще людей у групове, "Групове підписання зараз недоступне"
**In short:** "Групове підписання" makes a separate child document for every signer; "Спільне підписання" collects everybody's signatures on one document. Choose before sending.
**Not this:** strangers with a link -> `public-signing.md`; any one of several signs -> `any-one-signs.md`; reading without signature -> `inform-or-execute-row.md`.

## Where
- Document -> "Процес підписання" -> row "Групове підписання"; buttons "Запустити групове підписання", "Зупинити групове підписання", "Відновити групове підписання".
- API: look for the operation in the OpenAPI file.

## Who can
- Adding the row: whoever can edit the route -> `send-for-signing.md`. Stopping: whoever may recall a row -> `recall-from-signing.md`.
- The company setting "Групове та спільне підписання" must be on (it is by default).

## Before you start
- A document holds at most one group or joint row, never both; the second is refused. A joint row's signer is "Усі, хто має посилання"; a row with a named signer is an ordinary signature.
- No other active signing rows may be waiting: "Групове підписання не можна активувати, якщо є очікувані підписи".
- Put your own signatures on the original first if copies must carry them.

## Already filled in
none

## Steps
1. Add the row and the group of signers.
2. Set "Загальний термін збирання підписів" (a date) and "Термін підписання дочірніх документів" (days).
3. Launch.

## What it does not do
- Signers do not see one common document with all signatures: each has their copy.
- Stopping works on the original only: copies already made stay, signed or still waiting for their signer; recall an unsigned one on the copy itself.

## What happens by itself and to others
- **Sends a message:** for each listed employee a copy and a signing task appear as soon as you launch; a visitor of the public link gets a copy when they sign. A copy repeats the files and signatures of the original and is linked to it; those who already signed the original get access to every copy.
- With automatic sending on for the original, it is switched on for each copy too, and the copy's other rows go out by themselves.
- After the first copy exists the original does not become an ordinary draft again, even when stopped ("Групове підписання завершено"): it is not numbered or registered. Nor can it go the other way round: a registered document whose editing is not opened takes no new group or joint row. If the text needs a number, reserve it before starting (`../registration/reserve-number.md`).
- After the first copy the files to sign of the original cannot be changed, stopped or not: a corrected text goes into a new document with a new group signing, and waiting old copies are recalled one by one.
- A copy takes over the automatic registration of the original: each signed copy then registers itself and takes its own journal number.
- One signer cannot create a second copy; only a new permanent holder of the position, whose copy was signed by the previous holder, gets their own.
- Later changes of the original do not rewrite existing copies.

## Limits
- For joint signing on one document a refused signer, a signer of another stage or one who already has a visa or approval row is refused.
- "За вашим рядком підпису в цьому документі вже є відмова" (joint signing): you refused in your own signature row of the same document, so you cannot sign through the joint row. Ask whoever runs the route to send your own row again, and sign there.
- "Групове підписання зараз недоступне: перевірте статус документа й рядки підписання." is the error of an automatic rule that adds people to group signing. The rule adds them to a working group row, or starts one in a draft where no signing row is sent or waiting; a stopped, finished or refused group row, or a joint one, gives this error. Check these; if the group signing was stopped, press "Відновити групове підписання".
- Signers of the original's own rows, and employees the sender has no right to inform, get no copy: check the list after launch.
- Handing over a position's documents closes its open group tasks.

## Undo
- "Зупинити групове підписання" stops new copies but not reading: whoever has the public link still opens the document until the link is deactivated (`public-signing.md`). To reopen, send the group row again ("Відновити групове підписання"): those who already have a copy do not get a second one (except the new holder, see above). Stopping a joint signing removes its row, so add the row again.

## Related
- usually next: `add-signer.md`
- see `signing-deadline.md`, `refuse-to-sign.md`
