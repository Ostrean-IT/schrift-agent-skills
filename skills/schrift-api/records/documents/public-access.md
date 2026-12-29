# Open a document to anyone who has the link

**Asks like:** посилання для всіх, публічна оферта, щоб будь-хто міг відкрити, общая ссылка на документ, выложить договор для клиентов
**In short:** "Загальний доступ" lets every holder of the link read the document, and you do not control who forwards it.
**Not this:** a link for one known person -> `guest-link.md`; many clients each sign their own copy or one document -> `../signing/group-signing.md`, `../signing/public-signing.md`.

## Where
- Recipients of opening access or of a message -> "Загальний доступ" ("Усі, хто має посилання").
- The link: the row "Загальний доступ" in "Налаштування доступу" -> "Посилання".
- API: `OpenDocumentAccess`, then `OpenDocumentGuestAccess`.

## Who can
A position with the role "Зовнішні комунікації" (the roles "Власник" and "Адміністратор" alone do not give it). A key "for AI" needs irreversible actions allowed by the company owner.

## Before you start
On the free plan "Загальний доступ" is not offered, and opening access, a message or a signature request addressed to it is refused. Use a contact's own link if you must know who opened it.

## Already filled in
none

## Steps
1. Choose "Усі, хто має посилання" among the recipients.
2. Copy the link from its row.
3. Check the link is created: if only access was opened and the link request failed, copy it again.

## What it does not do
- **Opens access:** reading for anyone with the link: the document and what was opened to "Загальний доступ", not the whole history.
- To act (sign, write) a visitor must confirm an e-mail.

## What happens by itself and to others
- After a visitor confirms the e-mail a new contact may be created and shown in the access list.
- "Загальний доступ уже додано" means it is already there.

## Limits
One common access per document.

## Undo
"Посилання" -> "Деактивувати" in the "Загальний доступ" row. It stops the common link only: visitors who confirmed their e-mail stay participants with their own access - close each one (`close-access.md`). Copies already downloaded stay.

## Related
- instead: `guest-link.md`
- instead: `../signing/public-signing.md`
