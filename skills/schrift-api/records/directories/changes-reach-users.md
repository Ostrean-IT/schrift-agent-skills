# When colleagues see a directory change

**Asks like:** чи треба перезавантажити сторінку, почему коллега не видит новый тег, коли всі побачать зміни в довіднику, хто змінив довідник, неможливо видалити попередньо встановлені записи довідника, "Дію не виконано: запис системний або вже використовується"
**In short:** A saved directory change reaches the choice lists of open browser pages without a reload; a directory list already on screen may need one.
**Not this:** notifications about documents -> `../communications/email-notifications.md`.

## Where
- The history screen "Історія змін" shows who changed what.
- API: `ListActionsLog`, `ListAuditJournal`.

## Who can
The history screen: by default the owner and administrators, or a custom role with the right "Історія змін у розділі Адміністрування".

## Before you start
none

## Already filled in
none

## Steps
1. Save the change.
2. If a colleague does not see it, ask them to reload the page.

## What it does not do
- An open list of counterparties or tags does not redraw by itself after a colleague's change: reload the page. After your own file load in "Контрагенти" the list there reloads.
- The "Історія змін" tab inside a card (company, department, position, journal, role) shows only that record.

## What happens by itself and to others
- The browser receives a signal and asks for the changed records; the signal itself carries no data.
- The phone and desktop apps get the same signal while they are open, and also ask for changes when you return to the app or the connection comes back. Some less urgent changes come only with the next such request.

## Limits
- "Дію не виконано: запис системний або вже використовується. …" mostly does not mean a built-in record: the record is already used by documents, other records or settings. Switch it off or archive it instead of deleting: it is no longer offered for choice and stays where it is used. A group of attributes or of nomenclature must be emptied first. Built-in roles can be neither deleted nor switched off, nor their rights changed: create your own role.
- On the free tariff "Історія змін" opens an offer instead of the history. The history record is saved together with the change itself, without a delay.

## Undo
none

## Related
- `import-from-file.md`
- `own-fields.md`
