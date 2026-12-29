# All files in one place

**Asks like:** пам'ятаю файл, але не документ, где все мои файлы, де переглянути запропоновані версії, видалені файли, чи можна завантажити багато файлів одразу
**In short:** The section "Файли" lists files of all objects you may see. "На розгляді" shows only proposed versions of files you yourself are responsible for.
**Not this:** find a document -> `../documents/find-documents.md`; folders for a case -> `../documents/folders.md`.

## Where
- Main menu -> "Файли" (by default under "…"): filters "Мої файли", "На розгляді", "Видалені"; switch to "Папки" for folders.
- API: `ListFiles`.

## Who can
Every employee sees there only files they have access to.

## Before you start
none

## Already filled in
none; the page address keeps the chosen filter.

## Steps
1. Open the section, choose a filter or search by name.
2. For several files use "Вибрати файли", then download or delete them.

## What it does not do
- "На розгляді" does not show versions offered for other people's files: look in their documents.
- Opening access to ticked files works only when they belong to one object.

## What happens by itself and to others
none

## Limits
"Видалені" is the trash view; how long files stay there -> `delete-or-restore-file.md`.

## Undo
none

## Related
- `file-versions.md`
- `../documents/folders.md` - access to a folder does not open the linked documents
