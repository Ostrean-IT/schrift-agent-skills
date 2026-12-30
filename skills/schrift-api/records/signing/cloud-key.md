# Sign with a cloud key (Дія and others)

**Asks like:** підписати через Дію, подпись через Приватбанк, хмарний КЕП, не зчитується QR-код, чи треба пароль щоразу
**In short:** The key stays with a provider and you confirm the signature in its app. It suits personal signatures only, not the organisation's seal.
**Not this:** a key file or a token -> `sign-document.md`; the organisation's seal -> `seal.md`; from the Schrift mobile app -> `sign-from-phone.md`.

## Where
- Signing panel -> "КЕП / УЕП (Сертифікат)" -> tab "Хмарний ключ"; the menu "..." switches between Ukrainian and European keys, but no European cloud provider is offered yet.
- Ukrainian providers: Дія.Підпис, ПриватБанк SmartID, Вчасно.КЕП, АЦСК Україна.
- API: the signing operations take a signature file that is already made; confirming in the app of the provider stays with the person.

## Who can
- The same as for any signature: the performer of the row with the right to sign (`sign-document.md`).

## Before you start
- You need a cloud key already issued by the provider and its app on your phone. According to the help center, Дія.Підпис is made free in the Дія app by the holder of a biometric document (ID card or foreign passport).
- With Дія.Підпис the algorithm is chosen before signing: DSTU (the default) is used only in Ukraine, ECDSA in Ukraine and the EU -> `european-partner.md`.
- Cloud signing is unavailable for a seal ("Хмарне підписання доступне лише для особистих підписів. Електронні печатки не підтримуються."), for a file over the size limit and for files with equal names.
- XAdES cannot be made with a cloud key.
- АЦСК Україна makes only a detached CAdES signature of one document: no ASiC, no attached signature, no signature and seal in one go, no Вчасно documents.

## Already filled in
- When you use a key **file** instead, saving it in the browser is ticked in advance ("Зберегти ключ   на цьому пристрої (браузері)"). Saved keys are listed under "Ключі, збережені на пристрої".

## Steps
1. Choose the provider.
2. Scan the code ("Зчитайте QR-код сканером у застосунку … і підтвердіть підписання") or go to the app.
3. Confirm in the app. With Дія there are two confirmations: reading the certificate and signing.

## What it does not do
- One code does not last: it is valid for 5 minutes, then start again.
- A saved key **file** is not protected from others at this computer: choosing it can sign without asking for the password, so anyone who uses this browser can sign as you. On a shared computer do not save it, or remove it with "Видалити".

## What happens by itself and to others
- The result is a certificate signature on your row, the same effect as with a key file. According to the help center it is a qualified one; check "Тип підпису" on the signed row.

## Limits
- Mass signing in the web app: with ПриватБанк SmartID and Вчасно.КЕП every document asks for its own confirmation in the app; with a key file the key is read once for all. With Дія.Підпис or АЦСК Україна sign one document at a time (`sign-many.md`).

## Undo
- "Скасувати підпис": `cancel-own-signature.md`.

## Related
- usually next: `prove-signature.md`
- usually next: `legal-force-of-signatures.md` - what kind the signature will be
