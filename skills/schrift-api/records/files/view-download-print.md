# View, download and print a file

**Asks like:** як скачати договір з печатками, скачать все файлы документа архивом, роздрукувати з QR-кодом, чому в скачаному файлі немає штампів, надіслати колезі посилання на файл
**In short:** A downloaded copy with signature stamps is "Завантажити в PDF зі штампами"; the original file and a group download come without them. A link to a file opens it only for someone who already has access.
**Not this:** the whole document with signature files -> `../documents/download-with-signatures.md`; let someone see it -> `../documents/open-access.md`.

## Where
- View: double click the file, or "Переглянути"; arrows switch files.
- Download one: the viewer button "Завантаження" -> "Друкована форма" ("Завантажити в PDF зі штампами" or "Завантажити в PDF без штампів"), "Оригінальний файл" (for a PDF with stamps it is the copy without them), "Підписаний PDF (PAdES)" (only for a PDF signed in that format).
- Several: tab "Файли" -> "Вибрати файли" -> tick (or all with the header checkbox) -> "Завантажити": one archive.
- Print: "..." of the open file -> "Роздрукувати", "Роздрукувати QR код".
- One qualified signature: the signer row has "Завантажити підпис і підписані файли": the signature with the files it covers; everything at once -> `../documents/download-with-signatures.md`.
- Link: quick actions of the file row -> "Копіювати посилання".
- API: `DownloadFile`.

## Who can
Anyone who can open the file.

## Before you start
none

## Already filled in
none

## Steps
1. Open the file or tick files.
2. Choose the download item that matches the purpose: to show or print with marks - with stamps; to work on the text - the original.

## What it does not do
- "Оригінальний файл" and the group download carry no stamps.
- Copying a link gives no access to anyone.
- The file screens do not show who downloaded a file. The company action journal (API `ListAuditJournal`; the right "Історія змін у розділі Адміністрування" and a paid plan) records downloads by employees and keys; previews are listed only while the company setting that shows openings is on -> `../documents/document-history.md`.
- The QR code print item is absent when the file has no QR code or the company chose "Ніколи" for it -> `stamps-on-pdf.md`.

## What happens by itself and to others
A PDF is printed as it is shown, with its stamps. The file menu item "Перейти до події" shows which event added the file.

## Limits
The items with stamps appear only when there is something to stamp.

"Перегляд недоступний" (through the API "Зображення для перегляду файлу не знайдено або не сформовано"): there is no picture of the file to show; the original can still be downloaded.

## Undo
none

## Related
- usual next: `../documents/open-access.md` - when the colleague cannot open the link
- `stamps-on-pdf.md`
