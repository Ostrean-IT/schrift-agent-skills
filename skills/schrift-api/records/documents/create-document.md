# Create a document

**Asks like:** як створити документ, завести договір, создать исходящее письмо, кнопка "Створити" неактивна, як зареєструвати вхідний лист у системі, документ по шаблону
**In short:** A new document is made from a template or from scratch and starts as a draft. The mistake that costs most: thinking that signers and recipients already see it.
**Not this:** one like an existing one -> `copy-document.md`; create and sign at once -> `create-and-sign.md`; tied to an existing document -> `create-linked-object.md`.

## Where
- "Створити" -> a new document; choose a template or "Створити без шаблону".
- API: `CreateDocument`; templates are listed with `ListTemplates` / `ListDocumentTemplates`.

## Who can
The author works as one of their positions. A template can be limited to certain positions, and a template with a higher confidentiality level than the person's is hidden. Creating needs a role that allows actions in documents ("Користувач, усі права крім підпису" or "Користувач, усі права"); a read-only role cannot.

## Before you start
- If there is no "Створити без шаблону", the company requires templates: `create-without-template.md`.
- For an incoming document have the sender, the sender's number and date ready.
- A table part appears only with a template that has one: `table-part.md`.

## Already filled in
The chosen template fills what it was set up with: type, direction, subject, files, signing and mailing rows, registration, access, tags and fields. Without a template there are no signing or mailing rows.

## Steps
1. Choose the template.
2. Fill the subject ("Тема") and whatever the form asks for.
3. Press "Створити". If signing or mailing is set to start at creation, it starts too.

"Створити" stays inactive while the subject is empty, the type is not chosen, an incoming document has no sender, number or date, a required field that you may fill is empty, or a file is still loading.

## What it does not do
- A draft is not sent to anyone: people named as signers or recipients get the document only when it is sent or automatic sending ("Автонаправлення") is on.
- It does not give a registration number by itself unless automatic registration is chosen: `../registration/register-document.md`.

## What happens by itself and to others
- **Opens access:** people named in the access field get the document as soon as it is created.
- If there are linked objects, a step after creation may offer to open them to the new participants and, ticked already for a linked document, the new one to theirs; cancelling it keeps the document.
- Automation rules that match the new document run.

## Limits
The subject is limited to 100 characters in the form.

## Undo
A draft can be deleted: `delete-document.md`.

## Related
- usually next: `../signing/send-for-signing.md`
- making documents alike for everyone: `../automation/create-template.md`
- from another system: `../api/create-objects.md`
