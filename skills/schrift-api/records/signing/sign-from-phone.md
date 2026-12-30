# Sign from the phone

**Asks like:** підписати з телефону, подписать в мобильном приложении, я не біля комп'ютера, чи є підпис у додатку, Дія на телефоні
**In short:** The signer gets an event about the signing and can sign in the mobile app with a simple e-signature, a key file or a cloud key. A token and a row marked "Тільки КЕП" need a computer.
**Not this:** confirming a signature in a provider's app while signing on the computer -> `cloud-key.md`.

## Where
- Mobile app: the event about the signing -> the signing task or the document -> "Підписати".
- Tabs of the signing screen: "Простий е-підпис" and "КЕП / УЕП (Сертифікат)".
- API: look for the operation in the OpenAPI file.

## Who can
- The same person who may sign in the web app (`sign-document.md`).

## Before you start
- Look at the row: when it requires КЕП/УЕП (or the company uses only КЕП/УЕП) you need a key; otherwise a simple signature is allowed by the document.
- **Does not work when:** the row is marked "Тільки КЕП": it needs a key on a protected device, and the app takes neither a key file nor a cloud key for it. Sign it on a computer -> `hardware-token.md`.
- Cloud keys in the app: Дія.Підпис, ПриватБанк SmartID, Вчасно.КЕП and АЦСК Україна. Дія.Підпис does not sign a "Печатка" row.
- A key file must be on the phone: put it there before you travel.
- For the simple signature make the facsimile beforehand -> `own-facsimile.md`.

## Already filled in
- With a key file, saving the key on this device is **already ticked**. A saved key later signs without asking for its password: untick it on a phone that other people use.

## Steps
1. Open the event on the phone.
2. Read the files and press "Підписати". With several files the button appears after you have gone through them to the last one ("Перегляньте всі файли").
3. Choose the tab. Simple: check the facsimile and the date. КЕП/УЕП: choose the key file and enter its password, or choose the cloud provider and confirm in its app.
4. If the needed way is not offered, sign in the web app on a computer.

## What it does not do
- The signing screen has no field to draw a signature with a finger: it places the facsimile you already have.
- It does not read a token or smart card.
- Several documents are not signed in one pass on the phone: open them one by one, or use a computer -> `sign-many.md`.

## What happens by itself and to others
- The same as signing on a computer: the task closes and the row is signed. A later CAdES enveloped signature or seal made in the app is added to the existing signature file and keeps earlier signers.

## Limits
- Not every signature format is supported in the app: it then says "Формат підпису, необхідний для підписання документа, ще не підтримується в мобільному додатку.", and the document is signed on a computer.
- To refuse instead: "Відмовити" is in the app too -> `refuse-to-sign.md`.

## Undo
- `cancel-own-signature.md`.

## Related
- usually next: `cloud-key.md`
- see `sign-document.md`
