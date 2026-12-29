# E-mail templates

**Asks like:** зробити шаблон листа з підписом, чтобы письма всегда начинались одинаково, шаблон листа не з'являється при написанні, підставляється чужий текст замість шаблону
**In short:** An e-mail template gives a new letter its subject and text. It is not offered until "Доступний співробітникам для вибору" is on, and a person's own letter template in their profile replaces its text.
**Not this:** a template for documents -> `create-template.md`; sending to many contacts by schedule -> `scheduled-mailing.md`.

## Where
- "Адміністрування" -> "Документообіг" -> "Шаблони email", button "Шаблон"; tabs "Відомості", "Шаблон листа", "Версії".
- API: `CreateEMailTemplate`, `UpdateEMailTemplate`, `UpdateEMailTemplateText`, `CreateEMailTemplateLanguage`, `CopyEMailTemplate`, `DeleteEMailTemplate`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи email". In such a custom role the type and the availability switch also need "Шаблони та типи документів".

## Before you start
An e-mail type exists.

## Already filled in
- A new template is not available for choosing and has no text.
- A new letter takes the template marked "За замовчуванням", otherwise the first in the list; another one can be picked.

## Steps
1. Press "Шаблон", give name and type; "Повносторінковий шаблон" is for a ready HTML page.
2. Write subject and text. Auto-filled places: `<employee name_int>` or `<employee name_ext>` (your name), `<employee position_name>`, `<employee org_name>`, `<employee org_address>`, `<employee org_employee_phones>`. Use each once and only one of the two names: a repeat stays as typed.
   The phones come from the contacts of the employee and the organization: correct an old number there, otherwise letters keep carrying it.
3. "Доступ до листа": who should get access to the letters, see below.
4. Switch on "Доступний співробітникам для вибору".

## What it does not do
- A letter written by hand takes only the default-language text.
- No automation rule action sends a letter from a template.
- Limiting which positions see the template is not on this screen: once switched on it is offered to everyone who writes letters. "За замовчуванням" is not needed for that.

## What happens by itself and to others
- Where a position has "Власний шаблон листа" in the profile, that text is put into the letter instead of the chosen template's; the subject still comes from the template.
- **Opens access:** those listed in "Доступ до листа" are put into the field "Доступ у SCHRIFT" of a new letter written from this template and get access to it, not the e-mail copy; check the field before sending.
- Letters already written do not change.

## Limits
The type cannot be changed after letters were created from the template. "Видалити" works only for an active template with no letters: "Щоб видалити запис, не повинно бути створених за ним листів".

## Undo
"Архівувати" hides it from new letters; "Активувати" brings it back. 
**Cannot be undone:** "Видалити".
**Cannot be undone:** saving a new text replaces the old one. The tab "Версії" keeps versions made by mailings, which a client company does not run: copy the old text first.

## Related
- `scheduled-mailing.md`
- `../communications/email-notifications.md`
