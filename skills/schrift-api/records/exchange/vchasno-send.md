# Send and sign through Вчасно

**Asks like:** відправити договір у Вчасно, как подписать с контрагентом, у которого нет Шрифта, кнопки "Надіслати у Вчасно" немає, документ не пішов у Вчасно, змінили файл після відправки, "Вчасно сервіс не може обробити дію за документом", "Для Вчасно потрібно передбачити послідовність підписання"
**In short:** The counterparty signs in Вчасно and the result comes back to the document. Changing the file or the Вчасно signing rows before the first signature withdraws the document: send it again.
**Not this:** a tax program exchange -> `medoc-send.md`; a state body -> `state-bodies.md`; a link for a counterparty -> `../signing/outside-signer.md`.

## Where
- In the signing row of the counterparty choose "Платформа" = "Вчасно"; launching the row sends it. Or the document menu "Надіслати у Вчасно".
- API: `SendDocumentToVchasno`, `ConvertDocumentVchasnoMainFileToPdf`, `ResendDocumentToVchasno`.

## Who can
The executor of the document (or a position that manages the executor) with the rights "Зовнішні комунікації" (the owner and administrator roles alone do not give it) and "Об'єкти - Дії". No menu item: no connected organization or the document does not fit; a greyed one says why.

## Before you start
- One signed file: PDF, XML, DBF, TXT, PNG, JPG, DOC, DOCX, XLS, XLSX or RTF.
- Signatures only qualified, CAdES detached (not ASiC). A signature already given is not converted, and one more on top does not help: cancel the wrong one (`../signing/cancel-own-signature.md`) and sign again in the right format.
- E-mail and ЄДРПОУ for every signer. The certificate must carry the ЄДРПОУ or РНОКПП given in that signing row, a director's personal key too.
- Route: one Вчасно row per stage, stages strictly in turn, the first one is a signature, not "До відома". One row per company; all our signers are from one connected organization, which may add one more КЕП of another signer on the same stage, decided before the first signature. Every row names exactly one signer. Our seal goes only after our signature.
- **Does not work when:** the document is incoming (also one you created as incoming), its type is not among the exchanged ones, or signing tasks are already active, except our own signature or seal on a stage before all counterparty rows.

## Already filled in
none

## Steps
1. Sign or set the route, the counterparty after your stages.
2. Send and wait for "Документ надіслано у Вчасно".
3. If offered "Конвертувати файл у PDF?", decide before the first signature: otherwise Вчасно may offer it to the counterparty, the file changes and the approvals and signatures collected here become invalid. An approver can convert it if a rule offers "Запропонувати замінити файл на PDF для Вчасно".

## What it does not do
- Once there is a signature, the main file and the counterparty's Вчасно rows cannot be changed; other later changes are not passed to Вчасно.
- A ready signature file cannot be imported for a counterparty who signs through Вчасно, and execution by another person is not available.

## What happens by itself and to others
- **Sends a message:** the document goes to the counterparty; a copy they got stays with them.
- For an API key "for AI", a change that would delete the document in Вчасно is refused until irreversible actions are allowed.
- Our refusal of a Вчасно document is sent there; a counterparty's rejection cancels the document here even if registered.

## Limits
- "Вчасно підтримує тільки один файл, що підписується…": keep one signed file.
- "Вчасно тимчасово не відповідає, спробуйте пізніше": try later.
- "Під час надсилання документа у Вчасно сталася помилка": press "Надіслати повторно".
- "Для Вчасно потрібно передбачити послідовність підписання…": the route breaks the rules above, for example two companies on one stage, two rows of one company, a row without a single signer or our КЕП on two stages. Correct the rows and send.
- "Підпис документа повинен належати організації, яка має інтеграцію з Вчасно…": the row's position belongs to another organization than the one exchanging this document. Someone of that organization signs.
- "Документ уже надіслано у Вчасно з підписами: підписи вашої організації в ньому вже не можна додати, змінити, прибрати чи перенести на інший етап.": after the first signature the set of our signers is fixed.
- "Вчасно сервіс не може обробити дію за документом, оскільки він не був відправлений до Вчасно…": usually on our refusal to sign while the sending is not finished. Wait, refresh and repeat; if the row shows an error, solve it first. Our signature given meanwhile is accepted and goes later by itself.
- "Помилка надсилання документа у Вчасно…" on registration: our signature or refusal has not reached Вчасно yet. Wait, or press "Надіслати повторно" if offered, then register.
- "Конвертувати файл у PDF зараз неможливо…": the document is already sent or signed, the file changed, or its preview is not ready. Refresh and try later; before the first signature you can also load a ready PDF as a new version.

## Undo
`vchasno-recall.md`.

## Related
- `vchasno-connect.md`
- `../signing/order-and-stages.md`
