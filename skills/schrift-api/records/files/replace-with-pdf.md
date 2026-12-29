# Replace files to sign with PDF

**Asks like:** перетворити договір на PDF перед підписанням, заменить Word на PDF, щоб вигляд не поїхав, чому немає пункту заміни на PDF, чи злетять підписи після перетворення
**In short:** Turns the ready previews of Word and similar files into the current versions, so the look is fixed before signing. Qualified signatures already given become invalid.
**Not this:** download a PDF copy without changing the document -> `view-download-print.md`.

## Where
- Menu "..." of the document -> "Замінити файли для підписання на PDF".
- API: `ConvertDocumentMainFilesToPdf`.

## Who can
A position that may edit the document and add versions of each file to be converted.

## Before you start
- Only files to sign whose PDF preview is ready are offered; PDF, XML and Markdown files and supporting files are not changed.
- Files to sign must be open for changes -> `files-to-sign.md`.
- A document sent to an external exchange or received from one, e-mail included, is excluded (an incoming document registered by hand is not), with exceptions: an outgoing Вчасно document without valid signatures, and a ПТАХ document not yet taken by the agent; then the sending is withdrawn after your consent.

## Already filled in
none

## Steps
1. Choose the menu item.
2. Confirm "Замінити файли на PDF?" and the consents that appear.

## What it does not do
Does not delete the source file: it stays in "Версії".

## What happens by itself and to others
- **Cannot be undone:** qualified electronic signatures on the replaced versions become invalid and must be collected again.
- Simple signatures and approvals without a qualified signature stay valid, unlike with an ordinary new version.
- One event appears in the document; signers and performers get a copy.

## Limits
It works in companies with encryption too. If a chosen file is no longer current or cannot be converted, the whole action is refused. An infected file is not converted.

## Undo
The source version can be made current again -> `file-versions.md`; signatures that became invalid do not return.

## Related
- `stamps-on-pdf.md` - stamps are placed on PDF
- usual next: `../signing/send-for-signing.md`
