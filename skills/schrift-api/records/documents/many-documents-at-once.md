# Do one thing with many documents at once

**Asks like:** підписати все разом, масово поставити тег, відкрити доступ до сотні документів, сразу на все документы, массово изменить
**In short:** The list has ticks only for signing and downloading; tags, access, owner and status have no mass button.
**Not this:** one person's documents after they leave -> `../people/open-position-objects-to-another-position.md`; an export of the list -> `export-list.md`.

## Where
- Sign or refuse: main filter "Очікує на мій підпис" -> icon "Масове підписання".
- Download: `download-with-signatures.md`.
- Rules over a selection: menu "⋯" -> "Перерахувати правила".
- API: go through `ListDocuments` and call the operation for each document, for example `UpdateDocumentTags`, `OpenDocumentAccess`.

## Who can
Signing: whoever has something to sign. "Перерахувати правила" needs the right "Правила автоматизації" (change; by default the roles "Власник", "Адміністратор" and "Управління довідниками").

## Before you start
"Масове підписання" is shown only in the filter "Очікує на мій підпис" when there is something to sign.

## Already filled in
"Вибрати все" takes only the rows already loaded.

## Steps
1. Signing: press "Масове підписання", tick rows or "Вибрати все", then "Підписати" or "Відмовити". Details: `../signing/sign-many.md`.
2. Downloading: "Вибрати для архіву".
3. Tags, access, owner, status: make an automation rule with your condition, then in the needed selection choose "Перерахувати правила" and pick that rule. Without a rule picked all active rules are applied. There must be at least one rule, and the item is inactive while company automation is stopped.
4. Everything held by one position: change access to its objects (`../people/open-position-objects-to-another-position.md`).

## What it does not do
It is not limited to the rows you see: the count in the window also takes documents matching the selection that you have no access to.

## What happens by itself and to others
Whatever the rules do (tags, access, owner changes) reaches the people they affect.

## Limits
Signing skips rows where you cannot act.

## Undo
There is no common undo: reverse each change separately.

## Related
- instead: `../automation/recalculate-rules.md`
- instead: `tags.md`
- after: `change-owner.md`
