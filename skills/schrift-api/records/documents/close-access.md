# Take access away or leave a document

**Asks like:** забрати доступ, видалити людину з документа, хочу вийти з робочої групи, убрать сотрудника из документа, закрити собі доступ
**In short:** Closing access removes the person from the whole object, but it is refused while they own an unregistered document, have something open here, or see it through a journal.
**Not this:** stop notifications only -> `favourites-and-watching.md`; remove a whole position from everything -> `../people/close-position-access.md`; delete the document for everybody -> `delete-document.md`.

## Where
- "Налаштування доступу" -> their row -> "Закрити доступ"; your own row -> "Вийти з робочої групи".
- One event only: its details -> close access there.
- API: `CheckDocumentCloseAccess`, then `CloseDocumentAccess`; own events: `CheckDocumentCloseMyEventAccesses`, `CloseMyDocumentEventAccesses`; one event: `CloseEventAccess`.

## Who can
Closing another person's access needs the right "Управління доступом до об'єктів" and a position that itself has access to the object; a participant with the company owner role is removed only by a position with that role. By default the right is only in the roles "Власник" and "Адміністратор"; others get it by a custom role (`../people/create-role.md`). Anyone whose role allows actions can leave for themselves; with a read-only role this is refused. Closing one event is for the position that gave that access, while the company still allows changing the event, and later for a position that may change "Загальні налаштування" (by default only the role "Власник"); that time limit concerns your own positions, an outside contact or counterparty can be closed later too.

## Before you start
**Does not work when:** it is the owner of a document not yet registered (also a rejected one): change the owner first; the person has an open task, signature request or control here: finish, withdraw or reassign it; the position sees a registered document through its journal: change the journal rights.
**Another way:** when the ground is the journal and its rights must stay, undo the registration, choose another journal and register there (`../registration/undo-registration.md`). The document gets a new number, and everybody with the right to read the new journal sees it. The old readers lose it a little later, unless they have another ground: check the list and close what is left.

## Already filled in
none

## Steps
1. Open the list of participants.
2. Choose "Закрити доступ" (window "Закрити доступ?") or "Вийти з робочої групи".
3. Confirm.

## What it does not do
- A contact of a partner company keeps what was created in their own company, and then the button reads "Закрити доступ до події".
- Does not take back what was already read or downloaded.
- Leaving does not delete the object for others.
- In one event the access of its author, of the controller and access given automatically cannot be closed.
- Closes only the chosen participant: a person still sees it through another position of theirs or while acting for another participant, and anyone can through a "Загальний доступ" link (`public-access.md`).
- Does not remove the ground of the access: a registration journal (on a draft too) or a linked parent object can open it again by itself.

## What happens by itself and to others
- Messages the position had scheduled for later in this object are removed unsent, with no notice -> `../communications/write-message.md`.
The object leaves that person's lists; the others keep access. A colleague gets no notice and no event is written.

## Limits
A mistake made with a message can also be undone by deleting that event within the company time limit (24 hours by default); access closes unless there is another ground.

## Undo
"Відкрити доступ" again (`open-access.md`): the window says "Не можна скасувати дію, але ви можете відкрити доступ знову пізніше."

## Related
- instead: `favourites-and-watching.md`
- after: `open-access.md`
- instead: `../people/close-position-access.md`
