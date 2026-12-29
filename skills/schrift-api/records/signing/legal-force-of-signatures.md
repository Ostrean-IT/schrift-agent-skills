# Which signature has legal force

**Asks like:** чи має факсиміле юридичну силу, это настоящая подпись, чим відрізняється КЕП від простого підпису, яким підписом підписати договір, суд прийме такий підпис
**In short:** The product distinguishes a simple e-signature (the facsimile picture) from a certificate signature, qualified or advanced. The picture has no certificate and no verification protocol; whether it is enough for a particular document is a legal question for the company's lawyer.
**Not this:** forbid the picture altogether -> `signature-policy.md`; check an existing signature -> `prove-signature.md`.

## Where
- Signing panel tabs: "Простий е-підпис" or "КЕП / УЕП (Сертифікат)".
- On a signed row, the signature details show "Тип сертифіката" and "Тип підпису" for certificate signatures.
- API: look for the operation in the OpenAPI file.

## Who can
- Anyone who can see the document reads the details of its signatures.

## Before you start
- Ask what the other side, a state body or the contract itself demands. Do not promise legal force on the product's behalf.

## Already filled in
- A new signature row does not force a key unless the row, a template, a rule, an integration or the company setting says so.

## Steps
1. For a certificate signature of either kind: the row icon "Вимагається КЕП/УЕП" (it accepts both qualified and advanced).
2. To exclude advanced signatures: "Необхідний формат підпису" -> "Тільки КЕП".
3. After signing, read "Тип сертифіката" and "Тип підпису": "Кваліфікований" or "Удосконалений".

## What it does not do
- A requirement written as КЕП/УЕП does not mean qualified only.
- The product decides nothing about force. According to the help center, the simple signature rests on the company's document flow rules or an agreement of the parties, КЕП and УЕП are presumed equal to a handwritten one, and a signing date other than the date in the text does not make the document invalid: confirm with a lawyer.
- The picture does not identify the signer by a certificate: it shows who signed in the system by their account or guest link.
- A scan of a paper with a wet signature, attached as a file, is an ordinary file, not a signature.

## What happens by itself and to others
- A seal is a separate certificate signature of the organisation: `seal.md`.
- Documents exchanged through Вчасно or ПТАХ require КЕП/УЕП in CAdES format without an ASiC container.

## Limits
- A certificate signature is called "Кваліфікований" when the certificate is qualified and the key is on a protected device; otherwise "Удосконалений".
- Signing on a document that admits only qualified signatures refuses advanced ones with the message "Для цього документа допускаються лише кваліфіковані електронні підписи (КЕП). Удосконалені електронні підписи (УЕП) не допускаються".

## Undo
none

## Related
- usually next: `signature-policy.md` - to require keys for the whole company
- usually next: `import-signature.md` - a signature made elsewhere
- see `sign-document.md`
