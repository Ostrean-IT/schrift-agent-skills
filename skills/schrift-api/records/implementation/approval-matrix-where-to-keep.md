# Where to keep "who approves what"

**Asks like:** хто погоджує залежно від суми і проєкту, матриця погоджень, как настроить согласование по подразделениям, змінився погоджувач - правити всі правила, таблиця відповідальних
**In short:** the matrix lives either in rule conditions or in table rows read by functions; agree with the client who will keep the matrix up to date and where they expect to see it.
**Not this:** how to build a table and a function -> `../directories/custom-tables-and-functions.md`; who signs in a rule -> `../automation/rule-signers.md`.

## When it fits
Approvers depend on two or more things (amount, project, department, kind of document) and change more often than the process.

## What is there already
- Conditions in rules -> `../automation/rule-conditions.md`.
- Tables and functions that pick people -> `../directories/custom-tables-and-functions.md`.
- A route set in the template itself -> `../automation/template-route.md`.

## Ways companies took
- Seen in more than one company: table rows plus functions pick the approvers; the rules stay short and the matrix lives in the rows.
- Seen in more than one company: conditions in the rule, no tables.
- Seen in one company: an approver chosen by the value of a field.
- Seen in one company: mixed - tables pick the people, conditions in the rule pick the kind of document.

## Ask first
- How often approvers change, and who will change them: an administrator who should not touch rules points to tables.
- Do old documents follow the new approver -> `../directories/custom-tables-and-functions.md`.

## Order
1. Write the matrix as a table with the client first, whatever the final place.
2. Choose the place by who changes it and how often.
3. Put a condition that selects an approver on the step, not inside the recipient formula.
4. Test each line of the matrix on one document.

## Went wrong
- When the value that picks the approver changes after the route was made, the former approver's unsigned row goes only at the next pass of the document, and stays while the action is in error -> `../automation/why-rule-did-not-work.md`.
- When a condition "party field is empty" meets a document with no counterparty, it is true; add "the number of counterparties is more than 0" -> `../automation/rule-conditions.md`.

## How to see it works
Changing one row of the matrix changes the approver of the next new document, with no rule edited.

## Records
- `../directories/custom-tables-and-functions.md`
- `../automation/rule-conditions.md`
- `../automation/rule-signers.md`
- `../automation/recalculate-rules.md`
