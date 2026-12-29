# Export the document list to Excel

**Asks like:** вивантажити список в ексель, реєстр для бухгалтера, выгрузить документы в xlsx, перелік договорів за місяць
**In short:** The file holds only the first 300 documents of the current selection that you can see, so it is not necessarily the whole register.
**Not this:** download the documents themselves -> `download-with-signatures.md`; select what goes in -> `find-documents.md`.

## Where
- "Документи" -> menu "⋯" above the list -> "Експортувати список в XLSX" -> window "Завантажити звіт".
- API: `ListDocuments` page by page gives the rows without the 300 limit.

## Who can
Everyone, for the documents they can see.

## Before you start
Set the main filter "Усі" (the default "Контрольні" gives only documents with your active task) and narrow the type and period so that they fit into 300.

## Already filled in
The export takes the present main filter and conditions.

## Steps
1. Set the filters.
2. Choose "Експортувати список в XLSX".
3. If needed turn on "Використовувати сортування": "Дата", "Статус", "Виконавець" or "Файли".
4. Press "Вивантажити"; the file is Documents.xlsx.

## What it does not do
- Sorting orders the 300 rows taken; it does not decide which 300 are taken.
- A filter condition is not a column. The columns are "Номер", "Тема", "Дата", "Статус", "Виконавець", "Підписанти", "Сторони", "Файли", "Журнал реєстрації" and the amount.
- It does not contain the files.
- The "xlsx" button in "Задачі" makes a working time report, not a list of tasks.

## What happens by itself and to others
The window warns: "Звіт містить лише об'єкти, до яких ви маєте доступ. Буде вивантажено перші 300 об'єктів списку". A colleague with other access gets another file.

## Limits
300 rows. For more, export several periods.

## Undo
none

## Related
- usually first: `find-documents.md`
- instead: `download-with-signatures.md`
