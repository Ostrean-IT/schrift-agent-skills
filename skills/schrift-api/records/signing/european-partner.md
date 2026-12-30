# Sign with a European partner

**Asks like:** договір з партнером з ЄС, подпись для немецкой компании, чи приймуть наш КЕП за кордоном, європейський підпис, партнер має ID-картку
**In short:** Choose the signature algorithm and format before signing: European algorithms are RSA and ECDSA. Recognition of the signature abroad is a legal question the system does not decide.
**Not this:** an ordinary counterparty -> `outside-signer.md`; a file they already signed -> `import-signature.md`.

## Where
- Signing row -> expand -> "Необхідний формат підпису" -> "Тільки євроалгоритми (RSA, ECDSA)".
- Signing panel: the "..." menu of hardware keys has a European mode. No European cloud provider is offered yet.
- API: look for the operation in the OpenAPI file.

## Who can
- The one who may change the row sets the format; each signer signs their own row.

## Before you start
- Agree with the partner the format they can open (PDF signature or ASiC-E are common choices) and whether an advanced signature is enough.
- Your own key must be able to sign with a European algorithm: DSTU, used only in Ukraine, does not fit. With Дія.Підпис a row set to "Тільки євроалгоритми (RSA, ECDSA)" selects ECDSA itself; otherwise choose ECDSA before signing (DSTU is preselected).

## Already filled in
- The default format accepts any algorithm the key offers.

## Steps
1. Require КЕП/УЕП on the row and set the European algorithms.
2. Add the partner as a signer (`outside-signer.md`): they sign by the link without a Schrift account. Their European token, smart card or ID card works there too, through the program Fortify on their computer (`hardware-token.md`).
3. After signing, check both signatures (`prove-signature.md`), and if needed on the European Commission validator or czo.gov.ua.

## What it does not do
- Schrift does not tell whether the provider of a key is recognised in a given EU country: check it on the European Commission validator (step 3). According to the help center, Ukraine and the EU meanwhile treat each other's qualified signature as an advanced one: ask a lawyer before relying on it.

## What happens by itself and to others
- A key that cannot satisfy the required format is refused.
- Check the signer's name in the signature details of a foreign key yourself.

## Limits
- Format and combining cannot be changed once a valid signature is on the row.

## Undo
- `cancel-own-signature.md`, then change the requirement and sign again.

## Related
- usually next: `prove-signature.md`
- see `legal-force-of-signatures.md`
