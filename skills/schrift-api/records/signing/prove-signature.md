# Prove that a signature is valid

**Asks like:** як перевірити підпис, протокол перевірки КЕП для суду, доказать что подпись настоящая, скачать подпись для банка, чи відкриє контрагент наш файл підпису
**In short:** For a КЕП/УЕП row you can get a verification protocol and download the signature with the signed files. A simple e-signature has neither.
**Not this:** require a certain signature before signing -> `signature-policy.md`; take in a signature made elsewhere -> `import-signature.md`.

## Where
- Signed row -> "Отримати протокол перевірки підпису" and "Завантажити підпис і підписані файли". They appear on a row with a certificate signature or seal stored in Schrift; when the signature is broken by later edits, only the download stays.
- Hover over the signature mark: owner, identification code, organisation, issuer, validity, "Тип сертифіката", "Тип підпису", "Формат підпису".
- API: look for the operation in the OpenAPI file.

## Who can
- A person who sees the document and its signing rows.

## Before you start
- Check that the row has a certificate signature, not the facsimile.

## Already filled in
none

## Steps
1. Open the signed document.
2. On the needed row take the protocol; repeat on each signer's row.
3. Download the signature and the files and, if an independent check is needed, give them to an outside verification service (in Ukraine ID.GOV.UA or czo.gov.ua).

## What it does not do
- One protocol covers the signature of one row, not every signer.
- A protocol is not a legal opinion.
- Some formats do not offer repeated verification in the system.
- It does not show who opened a personal link. The first person to open it gets in without a code and acts as the contact; a later visit from another device asks for a code from the contact's e-mail. A picture signature given by the link therefore does not prove who pressed; a key signature shows the owner of the key: compare the name and the code in the certificate with the person.
- By the link a key is compared only with codes the contact card already holds: the person's code, or, when only the organisation's code is filled, that one. With no code in the card nothing is compared and somebody else's key passes.

## What happens by itself and to others
A trusted timestamp is added to every КЕП/УЕП signature made in Schrift (without it signing fails), so it can be confirmed after the certificate expires.

## Limits
- Formats: CAdES (.p7s: detached - a separate file beside the original; enveloped - the file is packed inside and needs Schrift or a validator to open), XAdES (.xml), PAdES (.pdf, readable by PDF viewers), ASiC-E (.asice, one container with files and signatures).
- The format is chosen **before** signing, on the expanded row, only when it requires КЕП/УЕП. A signed row is not converted.
- "Необхідний формат підпису": "КЕП чи УЕП" or "Тільки КЕП"; "Тільки євроалгоритми (RSA, ECDSA)"; "Тільки вибраний формат"; container "Будь-який", "Без контейнера" or "Тільки ASIC-E". The same in a template and a rule.
- "Поєднувати підписи": "Не поєднувати" - always an own file; "У межах організації" - one file for rows with this setting and the same organisation code; "По всьому документу" - one file for all rows with this setting. Not set: detached signatures are separate files, the other formats are added to the common file. A row without an organisation code gets its own file under "У межах організації". Only the same format combines; a separate XAdES file never does; an imported file arrives separate, and one from another company or Вчасно is never added to.
- Signatures combined into one container depend on each other: cancelling one affects the others in it.

## Undo
none

## Related
- usually next: `legal-force-of-signatures.md`
- see `european-partner.md`
- sign again with a key: cancel the old signature first (`cancel-own-signature.md`), require a key on the row, then send it
