# Signature stamps and the QR code on the PDF

**Asks like:** де буде штамп підпису, штамп закрыл текст, чому немає QR-коду на документі, отримати PDF зі штампами через API, передавати в ERP файл уже з підписами, як прибрати штампи, пересунути печатку на іншу сторінку
**In short:** Stamps are a drawing over the PDF: moving or hiding them does not change the signature. Another program (an ERP, a CRM) can take a file to sign as one ready PDF with the stamps on it, through the Schrift API. By default the QR code appears only while the file has no more than one signature.
**Not this:** download with or without stamps -> `view-download-print.md`; force of signatures -> `../signing/legal-force-of-signatures.md`.

## Where
- Company defaults: "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування" -> block "Штампи": "Ставити штампи підписів", "Ставити штампи печаток", "Найбільше штампів на файлі" ("Без обмеження" is possible), page, "Коли ставити QR-код".
- One file: open it -> "..." -> "Змінити розташування штампів" -> choose under "Показати штамп" ("Підписи", "Печатки", "QR код") and "Розташування", drag, "Зберегти розташування штампів".
- API: `UpdateDocumentFileStampLayout` moves stamps; `DownloadStampedDocumentFile` gives the PDF of one file with its stamps, as in the web app, in the language and time zone of the company.

## Who can
- Company settings: the right "Загальні налаштування" (change; by default only the role "Власник").
- One file: the right to change the file is not needed; anyone in the working group with the right "Об'єкти - Дії" can move stamps, after registration too.

## Before you start
"Змінити розташування штампів" is offered only for the current version of a file to sign, shown as PDF, that already has stamps.

## Already filled in
Company defaults of a new company: last page for signatures and seals; "Коли ставити QR-код" - "При одному підписі" (the other values are "Завжди" and "Ніколи"; the code goes on the first page).

## Steps
1. Ask how many people will sign before promising a QR code: with two or more signatures (seals do not count) it appears only with "Завжди".
2. Set the company default, or move the stamps on the one file.

## What it does not do
- Does not affect the force of signatures; with stamps off the document is signed just the same.
- The original file stays without stamps. The PDF with stamps is for viewing and printing; a signature is checked by the signature file.
- The QR code appears after registration (or after group signing is finished), not as soon as everyone has signed.
- On a copy made by an employee, scanning the code opens the document only for a signed-in person who has access; for a guard or a driver it proves nothing.

## What happens by itself and to others
- A saved layout applies to this version of this file for everybody; a new version starts from company defaults again.
- Company defaults apply at each showing, to files already signed too; a file whose layout was saved by hand keeps it, only stamps of signatures given after that follow the defaults.
- A registered incoming document without signatures gets a QR code with the sender's data.
- **Opens access:** a copy downloaded or printed from the guest page carries a QR code with that guest's own link: treat the copy like the link itself -> `../documents/guest-link.md`.

## Limits
- `DownloadStampedDocumentFile`: only the current version of a main file, up to 20 MB.
- **Does not work when:** by API the file has no stamps (then `AllowWithoutStamps=true` gives the PDF without them), has no PDF view, or the company uses encryption. The refusal is `Exceptions.StampedPdfNotCreated` with the reason in `reasonLabel`; with `retryable` true repeat later.
- "Найбільше штампів на файлі" is "Без обмеження" or 1 to 10; with more signatures the earliest ones are stamped. With "Ставити штампи підписів" off, facsimiles are not shown either.

## Undo
Move the stamps again, or change the setting back.

## Related
- `view-download-print.md`
- `../company/general-settings.md`
