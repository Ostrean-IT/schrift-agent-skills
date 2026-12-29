# Who did what and when in a document

**Asks like:** хто змінив документ, хто підписав і коли, история изменений договора, чому немає запису про дію, стрічка забита технічними записами
**In short:** The tab "Події" lists the actions on the document. It shows changes, not who only looked.
**Not this:** changes of company settings -> the company history of the administrator; a vanished document -> `document-vanished.md`.

## Where
- Document -> tab "Події"; "Показувати деталі змін" shows what was changed; a filter by event kind.
- API: `ListEvents`; company settings changes: `ListActionsLog`.

## Who can
Anyone with access to the document sees the events they have access to; they may not see all of them.

## Before you start
none

## Already filled in
Secondary events are hidden: tick "Показувати другорядні події" before concluding that something did not happen. The choice is remembered and applies to other documents and tasks too, until "Скинути".

## Steps
1. Open "Події".
2. Turn on secondary events (such as an added link or a changed access level) and, if needed, the change details.
3. Two identical documents from a counterparty: compare "Документ створено" and "Події" of both - who sent them, when and under what number.

## What it does not do
- The tab does not show who read the document. A separate company action journal (API `ListAuditJournal`; the right "Історія змін у розділі Адміністрування", by default the roles "Власник" and "Адміністратор", and a paid plan) includes openings of documents only while the owner's setting "Показувати відкриття документів і задач у журналі аудиту" is on; it is off by default, the web app has no switch for it and an API key cannot change it, so do not promise it. Downloads of files by employees and keys are recorded there without that setting -> `../files/view-download-print.md`.
- A change of a file is an event, but what exactly changed in the text is seen only in marked changes or by comparing versions.

## What happens by itself and to others
Actions of an integration or an AI assistant show the employee and the API key.

## Limits
Company settings history ("Історія змін") needs the same right "Історія змін у розділі Адміністрування" and a paid plan.

## Undo
Entries cannot be edited here, but an author can delete some events of their own within a limited time (super-administrator mode has no such limit).

**Cannot be undone:** deleting an event may also reverse what it did, such as a signature.

## Related
- `../files/file-versions.md`
- `document-vanished.md`
