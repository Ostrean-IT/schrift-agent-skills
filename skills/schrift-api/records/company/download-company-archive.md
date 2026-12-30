# Take a copy of the company's documents

**Asks like:** вивантажити всі документи, зробити резервну копію, скачать архив документов перед уходом, кнопка «Завантажити» сіра, чи є бекап компанії, чи можна забрати документи на безкоштовному тарифі, "Триває архівація даних компанії"
**In short:** The button packs the main files and signatures of the company's documents for a period into a download. It is not a full copy of the company, and in an encrypted company the archive does not get the encrypted files.
**Not this:** the documents section has a command with the same name "Завантажити архів документів" in its "..." menu, which takes only the documents this person sees there; a list of documents as a table, or files of one document -> the documents section; closing the company -> `close-or-restore-company.md`.

## Where
"Адміністрування" -> "Акаунт компанії" -> tab "Інформація про компанію" -> "Резервне копіювання даних" -> "Завантажити архів документів".
API: DownloadDocumentsArchive. It gives only what the API key may see, in several parts.

## Who can
Those who may change "Загальні налаштування" (by default only the owner). It works on every tariff, the free one too. The archive takes documents of the whole company, not only those this person has access to.

## Before you start
**In a company with encryption (Schrift Encryption):** files encrypted with the company key are left out of the archive; they are only listed in a file "_errors.txt" inside it. Such files are downloaded from the documents themselves.
A company blocked for non-payment can still take the archive in the web app until the company is closed; by an API key it is refused.
Keep enough disk space and a stable connection: the download runs in the browser.

## Already filled in
The period "З" / "До" is empty.

## Steps
1. Press "Завантажити архів документів". A window with "Період:" opens.
2. Choose both dates. The window says empty fields mean the whole time, but "Завантажити" stays grey until both are chosen: for everything, set a wide range.
   The window then shows how many documents will be processed.
3. Press "Завантажити" and keep the tab open until "Завантаження завершено".

## What it does not do
- No additional files, tasks, chats, letters, cards or directories.
- A document with neither a main file nor a signature file is not included.
- A deleted, missing or infected file is skipped and listed in "_errors.txt".
- It does not add anything to the list "Доступні резервні копії": that list shows copies that already exist, each with its own "Завантажити".

## What happens by itself and to others
The result is a .zip with the files and their signature files. According to the help center the signatures are in standard formats (.p7s or asice-e) and can be checked on official portals.

Each downloaded file is written to the company's action log.

## Limits
The period is applied to the registration date of a document, or to its creation date when it has no registration date (some companies count the sender's date). If it ends with "Помилка під час завантаження архіву", run it again, with a shorter period.

"Триває архівація даних компанії" is not caused by this button: a full copy of the company is being made, and until it ends nobody can work in the company. The page returns by itself. If it lasts long, write to support (`../account/ask-support.md`).

## Undo
none. Nothing in the company changes.

## Related
- often before: `close-or-restore-company.md`
- also: `general-settings.md`
- overdue payment: `renewal-and-debt.md`
