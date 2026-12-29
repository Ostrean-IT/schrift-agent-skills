# Link documents to each other

**Asks like:** прив'язати рахунок до договору, связать письмо с ответом, усе по одній справі в одному місці, "Документи вже пов'язані", видалити зв'язок
**In short:** A link connects two existing documents or other objects. It gives nobody access to the other one.
**Not this:** make a new linked object -> `create-linked-object.md`; keep papers together by hand -> `folders.md`.

## Where
- Document -> tab "Зв'язки" -> "Зв'язок" (list or graph); "Видалити зв'язок" removes.
- API: `AddDocumentLink`, `DeleteDocumentLink`, `ListDocumentLinks`, `ListLinkCandidates`.

## Who can
- Adding: access to both objects and a role that allows actions.
- Deleting: your position must be allowed to control whoever made the link, otherwise there is no "Видалити зв'язок"; while the company setting "Вільна постановка задач" is on (the default) that is any colleague's link. In super-administrator mode any user link can be deleted; the role "Адміністратор" alone does not give this.

## Before you start
Both objects must be visible to you.

## Already filled in
none

## Steps
1. Press "Зв'язок".
2. Choose the object and the kind: "На додаток" or "У відповідь".
3. A step may follow that offers to open access to linked objects.
   - **Opens access:** only to the ticked ones; they start unticked.

## What it does not do
- Gives no access to the other object; in an attribute or list without access only the number shows.
- Does not merge the documents.

## What happens by itself and to others
- Objects linked together form one package: events, files, tasks and access of the whole package are shown in the tabs; the filter "Пакет" there chooses the whole package or separate objects.
- Some links appear by themselves: a reply to an incoming letter, exchange replies and links made by rules.

## Limits
If the two objects already belong to one package, even through others, a second link is refused: "Документи вже пов'язані". Neither the web app nor the API operations make parent-child links.

## Undo
"Видалити зв'язок"; access already opened stays, close it separately (`close-access.md`). Links made by the system cannot be deleted by API.

## Related
- `open-access.md`
- a reply that needs its number early: `../registration/reserve-number.md`
