# Who may create documents from a template

**Asks like:** щоб цим шаблоном користувалась тільки бухгалтерія, я не бачу шаблон у списку, почему сотрудник не может выбрать шаблон, закрити шаблон від інших
**In short:** An empty list on the template means everybody; the first name you add closes the template to everyone not listed. It limits creating from the template, not who reads the documents.
**Not this:** who sees the created documents -> `../documents/who-has-access.md` (preset for new ones: "Доступ до документа" on the template); who may edit templates -> `../people/create-role.md`.

## Where
- Template card, field "Хто може створювати документи за шаблоном", whose hint says that with nobody listed the template is open to everyone.
- API: `UpdateTemplate`, the access list; read it first with `GetTemplate`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи документів".

## Before you start
Decide the full list: organizations, departments, positions. It names positions, not people. Your own position may be left out: the template stays in your directory, but you cannot create documents from it.

## Already filled in
A new template has nobody listed, so it is open to all once switched on.

## Steps
1. Add who may use it. A department covers its sub-departments too.
2. "Рівень доступу" of the template goes to every new document, and people whose appointment has a lower level do not see the template in the list.
3. Through the API send the whole new list: it replaces the old one. An empty list opens the template to everyone.

**When a person says "I do not see the template"** check in this order: the switch "Доступний співробітникам для вибору" is on; the template is not in "Архів"; their position, department or organization is in the list or the list is empty; the access level of their appointment is not below "Рівень доступу" of the template; the direction of the document they create matches the template.

## What it does not do
- It does not close existing documents created from the template.
- **Another way:** automation rules and the system's own imports put this template on a document whatever the list says -> `rule-changes-document.md`. A program creating documents through the API is held to the list by the positions of its key.
- It does not stop those who manage templates from adding their own position to it.
- It does not hide the template in the directory from those who manage templates.

## What happens by itself and to others
- Positions left off the list no longer get the template when creating a document, copying one made from it or changing the template of one; this holds for an administrator creating a document too.
- A person who moves to another position gets the templates of that position.

## Limits
none

## Undo
Remove the names; with the list empty the template is open to everyone again.

## Related
- `create-template.md`
- the position lost the whole section or button -> `../people/missing-section-or-button.md`
