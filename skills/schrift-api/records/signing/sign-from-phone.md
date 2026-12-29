# Sign from the phone

**Asks like:** підписати з телефону, подписать в мобильном приложении, я не біля комп'ютера, чи є підпис у додатку, Дія на телефоні
**In short:** The signer gets an event about the signing and can sign on the phone; a key file works in the mobile app. Which other ways the app offers is not known here, so with a deadline near keep the computer as a second way.
**Not this:** confirming a signature in a provider's app while signing on the computer -> `cloud-key.md`.

## Where
- Mobile app: the event about the signing -> the signing task or the document.
- API: look for the operation in the OpenAPI file.

## Who can
- The same person who may sign in the web app (`sign-document.md`).

## Before you start
- Look at the row: when it requires КЕП/УЕП (or the company uses only КЕП/УЕП) you need a key; otherwise a simple signature is allowed by the document.
- A row marked "Тільки КЕП" does not take a key kept in a file: it needs a key on a protected device.
- not verified: whether the app offers the simple signature, cloud keys (and which providers), a token, or signing several documents at once.

## Already filled in
none

## Steps
1. Open the event on the phone.
2. Go to the signing task and sign.
3. If the needed way is not offered, sign in the web app on a computer.

## What it does not do
- not verified: drawing the signature with a finger.

## What happens by itself and to others
- The same as signing on a computer: the task closes and the row is signed. A later CAdES enveloped signature or seal made in the app is added to the existing signature file and keeps earlier signers.

## Limits
- Not every signature format is supported in the app: it then says "Формат підпису, необхідний для підписання документа, ще не підтримується в мобільному додатку.", and the document is signed on a computer.
- not verified: size and file limits in the app.

## Undo
- `cancel-own-signature.md`.

## Related
- usually next: `cloud-key.md`
- see `sign-document.md`
