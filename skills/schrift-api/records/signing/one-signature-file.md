# Collect several signatures in one signature file

**Asks like:** як зібрати підписи в один p7s, чому два файли підпису замість одного, объединить подписи двух организаций, контрагент просить один файл з усіма підписами, підпис директора і печатка в одному файлі, прапорець "Поєднувати підписи"
**In short:** Tick "Поєднувати підписи" on the signing row **before** it is signed: its signature is then added to the earlier signature file. Signatures already saved as separate files are not merged afterwards.
**Not this:** download signatures together with the files -> `../documents/download-with-signatures.md`; which formats exist -> `prove-signature.md`.

## Where
- Document -> "Процес підписання" -> expand the signing row -> "Поєднувати підписи" -> "Не поєднувати", "У межах організації" or "По всьому документу". The same in a template and a rule.
- API: look for the operation in the OpenAPI file.

## Who can
- Whoever may change the row (`send-for-signing.md`). A guest who signs by a link follows the setting of the row but does not see it.

## Before you start
- The setting is offered only on a row that requires КЕП/УЕП.
- "У межах організації" needs the organisation code on the row: "Без коду організації рядок підписується окремим файлом".

## Already filled in
- The box is not ticked. Then each detached signature is a separate file, and enveloped, ASiC-E and PAdES signatures are added to the common file.

## Steps
1. Expand the row that signs later and tick "Поєднувати підписи".
2. Choose "По всьому документу" for one file across organisations, or "У межах організації" for one file per organisation.
3. Send the row and sign.

## What it does not do
- It does not merge files that already exist.
- **Another way:** to join a signature already saved separately, cancel the later signature (`cancel-own-signature.md`), tick the box and sign again.
- It does not change the format: a signature joins only a file of the same format. Separate XAdES (.xml) files are never combined.

## What happens by itself and to others
- The signature is added to the latest suitable file, whatever the setting of the earlier rows and whether they were signed in Schrift or imported. With "У межах організації" suitable is only a file where every signature has the organisation code of the row.
- An imported CAdES signature follows the setting of the row it is imported to; if the files cannot be joined, both are kept.
- Earlier signatures in the file stay valid.

## Limits
- Never added to: a file with a row set to "Не поєднувати", and a signature file exchanged through Вчасно or ПТАХ.
- If the main files changed after the previous signature, the next one is a separate file.
- "Спільний файл підпису змінився. Повторіть підпис.": somebody signed at the same moment; sign again.

## Undo
- The setting cannot be changed while the row has a valid signature. Signatures in one file fall together when one is cancelled: `cancel-own-signature.md`.

## Related
- usually next: `prove-signature.md`
- see `import-signature.md`, `seal.md`
