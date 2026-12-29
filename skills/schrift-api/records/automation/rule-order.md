# Order of rules and steps

**Asks like:** яке правило спрацює першим, поменять порядок правил, крок додав а він не виконується, видалити крок правила, правила перебивають одне одного
**In short:** Rules run from top to bottom of the list; steps inside a rule follow the outcome links, not their numbers. A step added by the button "Крок" does nothing until an outcome leads to it or it becomes number 1.
**Not this:** conditions -> `rule-conditions.md`; rules fighting with manual edits -> `manual-change-and-rules.md`.

## Where
- "Правила автоматизації": drag a rule in the list. Inside a rule: outcomes "Є відповідність умовам" and "Немає відповідності умовам", list or graph view.
- API: `UpdateAutoRule` (place), `UpdateAutoRuleStep`, `CopyAutoRuleStep`, `DeleteAutoRuleStep`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
Write down which step follows which for "yes" and "no".

## Already filled in
A new rule goes to the end of the list; a copy is placed right after its source.

## Steps
1. Drag rules into the needed order; active and inactive ones are moved within their own group.
2. In a step pick "Наступний крок" for each outcome: another step, "Додати крок", or "закінчити правило".
3. Put rules that prepare data (type, template, fields, parties) above those that rely on it (signers, access, blocking).
4. Note: choosing "Додати крок" inside the step window creates the step at once and closes the window without saving its other unsaved changes. Press "Зберегти" first.

## What it does not do
- The number on a step is not set by hand: it is counted anew from the links, and the rule starts at number 1.
- **Does not work when:** after relinking a leftover step nothing leads to becomes number 1 and starts the rule instead of yours: link or delete such steps first, then look at the numbers.
- A later rule does not cancel an earlier one by being lower; it works on the document as the earlier rules left it. The exception is a signing row of the same position:
- **Does not work when:** several actions give one position a visa, agreement, approval or signature: the position gets one row, not several, and the lower action rewrites it unless that action has "Зберігати раніше запланований підпис". If both name the position directly, the lower one shows a setting error, unless it has that mark or "Пропускати дію, якщо отримувача не знайдено". Work, information, review and seal rows are separate.

## What happens by itself and to others
- Later conditions see values changed by earlier actions in the same pass.
- Two rules that set different values of one thing (owner, journal, who registers, a field) on the same document both act on every pass, and the lower one is applied last. For the owner this changes it twice each time and withdraws unanswered signature requests: make their conditions exclude each other.
- The same step runs at most six times in one pass, so a loop stops.
- Deleting a middle step links its neighbours through its outcomes.

## Limits
none

## Undo
Drag back, or relink. 
**Cannot be undone:** deleting a step with its actions, or relinking so that a step is no longer reached: a later pass removes its unfinished results, and tasks made by "Створити задачу" go with all done in them -> `rule-sends-and-assigns.md`.

## Related
- `create-rule.md`
- `recalculate-rules.md`
