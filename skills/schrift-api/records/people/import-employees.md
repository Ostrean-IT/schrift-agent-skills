# Load employees and structure from a file

**Asks like:** завантажити співробітників з Excel, імпорт працівників, загрузить список сотрудников, масово додати людей, завантажити структуру з файлу, файл завантажено частково
**In short:** Loads departments, positions, employees and assignments from an Excel template. It only adds: nobody who already exists is changed or ended, and no invitations are sent.
**Not this:** one person -> `create-employee.md`; correcting existing cards -> `edit-employee-card.md`.

## Where
- "Адміністрування" -> "Довідники" -> "Організаційна структура" -> "Завантажити з файлу" -> "Завантажити шаблон файлу", then "Завантажити свій файл" ("Excel файл за шаблоном"). The screen "Співробітники" has no such button; the one in "Контрагенти" takes the same file.
- API: `ImportDictionaries` - one request can add, change and delete, so it is the bulk way to end or change many assignments.

## Who can
- Right "Організаційна структура та Співробітники" (change); each kind of record in the file needs its own change right.
- A department administrator does not see the button; a position that also has the owner or administrator role is not limited this way.

## Before you start
- The sheets keep the template names: `Organizations`, `Departments`, `Positions`, `Employees`, `Assignments`, `Contact details`.
- Give every record its own external key: an employee row without `EmployeeExternalKey` is skipped.
- People and positions entered by hand have no key, so the file does not recognise them and can create them twice: compare with what is already there first.
- A department row names its organization, and its parent department stands above it or already exists.
- A reference to a record that is neither in the file nor in the company fails the whole file.
- An assignment row needs the type, the start date and the access level.
- A row marked as validated needs the separate right "Валідація контрагентів" (by default only "Власник").

## Already filled in
An empty gender becomes "not set"; short and full name are built from the parts of the name.

## Steps
1. Download the template and fill it in.
2. "Завантажити з файлу" -> "Завантажити свій файл".
3. Read the message with the numbers.
4. Invite each person from the card (`invite-employee.md`).

## What it does not do
- Sends no invitations, even with the e-mail filled in.
- **Does not work when:** the key of a row already exists: the row is skipped, nothing is updated or deleted.
- Does not check that the identification code is unique.

## What happens by itself and to others
- "Файл завантажено: додано …" - everything was added.
- "Файл завантажено частково: додано …, пропущено … (ключ уже є: …, без ключа: …)" - some rows were skipped; row numbers are not named.
- "Файл не завантажено. Аркуш «…», рядок …: …" - nothing was saved.
- Sheets with other names are not loaded and are named: "Нерозпізнані аркуші не імпортовано: …".
- The e-mail from the file becomes the invitation address: inviting to another one is refused until the card is changed.
- **Opens access:** an assignment row without roles gets all roles of the position, signing ones too.
- Assignments from the file work as ordinary ones, see `assign-person-to-position.md`.

## Limits
- One file at a time, .xlsx or .xls.
- Loading again does not duplicate rows with a key, but assignments and contacts without a key are created or tried again.
- A date without a time is read as midnight UTC, so an assignment starts or ends at that moment, not at local midnight.

## Undo
No common undo: extra cards are deleted or archived one by one.

## Related
- usually next: `invite-employee.md`
- needs first: `create-position.md` - unless the positions are in the same file
