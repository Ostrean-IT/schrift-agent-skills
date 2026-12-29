# Star an object or follow its events

**Asks like:** додати в обране, стежити за документом, не приходять повідомлення по договору, слишком много уведомлений по задаче, поставить звёздочку
**In short:** The star is only a personal bookmark; to get news about everything shared in an object you need event tracking, which is not a full mute when turned off.
**Not this:** labels everybody sees -> `tags.md`; keeping a row at the top of "Комунікації" -> "Закріпити".

## Where
- Star on a document, task, event or file; the filter "Обрані" above the list.
- Tracking: the bell "Відстеження подій" at the top of the card -> "Увімкнути сповіщення" / "Вимкнути сповіщення".
- API: `ChangeDocumentFavorite`, `ChangeTaskFavorite`, `ChangeEventFavorite`, `ChangeFileFavorite`, `ChangeDocumentNotification`, `ChangeTaskNotification`. No bulk way in the web app.

## Who can
Anyone who sees the object and whose role allows actions (a read-only role does not), each for their own position. Nobody switches tracking for a colleague.

## Before you start
none

## Already filled in
The author of a document or task tracks it from the start.

## Steps
1. To bookmark, press the star.
2. To follow an object, press the bell and turn notifications on; the window also shows who follows.
3. To quiet one object that sends too much, turn them off there.

## What it does not do
- The star changes no access, order of the list or notifications. (A star on a tag or party in the filter window is different: it lifts that value to the top of its list.)
- Tracking does not show all actions: only events open to the whole work group arrive. A message addressed personally to other people does not.
- Turning tracking off does not stop events where the author chose you with a notification, including messages addressed to you.

## What happens by itself and to others
- With tracking on, every shared event comes to you as unread, and it brings back an object you removed from "Вхідні".
- Stars and tracking are yours only; other participants' marks do not change.
- If a colleague must follow an object, they press the bell themselves; you can only choose them in a message.

## Limits
none

## Undo
Press the star or the bell again.

## Related
- instead: `tags.md` - marks for everybody
- instead: `find-documents.md` - find starred documents with the filter "Обрані"
