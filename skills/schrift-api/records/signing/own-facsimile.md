# Make my own facsimile

**Asks like:** як зробити свій підпис картинкою, загрузить свою подпись, змінити факсиміле, немає кнопки намалювати підпис, чужой почерк в подписи, "Підпис не знайдено"
**In short:** The facsimile is the picture placed by a simple signature; you type, draw or upload it in your profile. It is not a key and gives no certificate.
**Not this:** get a certificate key -> `cloud-key.md`; the company stamp -> `seal.md`; which force it has -> `legal-force-of-signatures.md`.

## Where
- Profile -> tab "Підпис"; also from the signing panel when you have no facsimile yet.
- "Надрукувати", "Намалювати" or "Завантажити".
- API: `GetPositionFacsimile` reads the picture of a position; `CreatePositionFacsimile` only creates a missing one for another employee, never your own.

## Who can
- Each employee changes only their own.
- Someone signing for a position (assistant, acting) uses the facsimile of the person on that position. If that person has none, one is made from their first and last name and saved as theirs; an existing one is not replaced.

## Before you start
- With the company setting "Факсиміле лише надруковане, одним шрифтом" you can only type it in the company font: drawing, uploading and other fonts are refused ("У компанії факсиміле можна лише надрукувати шрифтом …"), and a facsimile of another kind is redrawn in that font at your next sign-in.

## Already filled in
- If you have none, the web app makes one from your first and last name at sign-in, so the first signature may carry a picture you did not draw.
- The typed variant offers your name as text.

## Steps
1. Open the tab "Підпис".
2. Press the edit or create button and pick a way.
3. Save.

## What it does not do
- A saved facsimile cannot be deleted, only replaced; clearing the drawing field removes nothing.
- It does not make you able to sign rows that require КЕП/УЕП.

## What happens by itself and to others
- The picture is kept with the employee and is used whenever you, or someone signing for your position, sign with a simple signature.
- Replacing it does not change signatures already given: they keep the old picture.

## Limits
- Upload accepts images only; a wrong file is rejected and the old facsimile stays.
- "Підпис не знайдено" when signing through the API with a simple signature: the signer has no facsimile. The person makes one here (signing in to the web app also creates it); for another employee use `CreatePositionFacsimile`.

## Undo
- Make and save the previous variant again; there is no history button.

## Related
- usually next: `sign-document.md` - sign with it
- usually next: `signature-policy.md` - one look for the whole company
