# Conditions of a rule step

**Asks like:** щоб правило спрацювало тільки для договорів понад суму, условие по отделу и типу документа, правило спрацьовує на всі документи, якщо підпис уже є, підпис директора тільки після підпису юриста
**In short:** Conditions decide whether a step acts. A step without conditions fits every document, and the web screen does not warn about it.
**Not this:** who is chosen by the action -> `rule-signers.md`; why a rule skipped a document -> `why-rule-did-not-work.md`.

## Where
- Rule card, button "Змінити" on a step, block "Умови", then "Зберегти". The step list itself is for viewing.
- API: `CreateAutoRuleStep`, `UpdateAutoRuleStep`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
Know which field holds the data. In an active rule saved conditions work at once: prepare the change in a copy (`CopyAutoRule`, or "Скопіювати"), which is off; test it -> `create-rule.md`. To replace the original, switch the copy on first, then the original off: planned signing rows the copy also wants pass to it with their requests (not where its action has "Зберігати раніше запланований підпис"). In the other order a pass in between recalls them. In either order tasks of "Створити задачу" are deleted with all done in them and made anew empty, and "Направити документ" without a stage is sent again. Correcting the same action keeps its task and sends nothing again.

## Already filled in
A new step has no conditions; both outcomes end the rule.

## Steps
1. Add conditions ("Додати умову") and groups ("Додати групу"), joined by "І" or "АБО". Fill every condition: an unfinished one is not saved, nor is an empty group.
2. With several values picked, "=" fits any of them and "≠" requires none of them.
3. For signatures already on the document use "Умова підписанта": "є", "немає" or "усі", then "Тип підпису" and "Стан підпису" ("поставлено", "не поставлено", "відмова", "недійсний"). All parts of one such condition describe the same row; two conditions may be met by two different rows. "усі" is not met when there is no such row: add "немає" through "АБО". A stage cannot be tested. "Умова кроку з призначеною посадою працює лише з тригером «Нове штатне призначення на посаду»": only a rule with that trigger can compare the signer with "Призначена посада"; elsewhere name the position another way.
4. After everybody has signed: "Усі підписи отримано". To add one signer only after another has signed, put that signer in a separate step with "Умова підписанта" "поставлено": actions of one step are planned together.
5. Set "Наступний крок" for "Є відповідність умовам" and "Немає відповідності умовам". Then check which step is number 1 -> `rule-order.md`. The comment icon beside an outcome writes your text into the document's rule log.
6. A threshold (a sum above which a director signs) is a condition on the amount; values kept in your own table are read through functions; a field filled from your own directory can be tested by the attributes of its value.
7. Parties are tested one by one: a condition is met if any of them fits. "Кількість контрагентів" and "Кількість організацій" count the whole field and are 0, not empty, when there are none.

## What it does not do
- A match does not mean the actions succeeded: a failed action is noted in the rule log and the others go on.

## What happens by itself and to others
- **Does not work when:** a checkbox was never touched: it is empty, not "Вимкнено", so a condition on "Вимкнено" skips the document; test it with "Пусте".
- An empty field satisfies "Не дорівнює" and "Не містить", and does not satisfy positive checks: add a "Не пусте" condition when empty documents must be left out. "Пусте" on a detail of a party also fits a document without parties.
- "Не містить" with several words is met as soon as one of them is absent: give each word its own condition joined by "І". Words are also found inside longer words and numbers ("5" in "2025").
- Rules run on registered documents too, at any later change of them, and can then change attributes, send or delete. To keep them out add a condition on the status: "Чернетка", "Рев'ю", "Підписання", "Групове підписання", "Реєстрація".
- Removing all conditions from a step makes its "no match" outcome end the rule.
- **Cannot be undone:** when a condition stops holding, also after you edit it, a later pass removes the unfinished results of the step and deletes the task made by its "Створити задачу" with everything done in it -> `rule-sends-and-assigns.md`.

## Limits
none

## Undo
Edit the conditions back. Rows already removed are made again at the next pass, signatures given stay as they are; a deleted task is not restored, a new empty one is made.

## Related
- `rule-order.md`
- `../directories/custom-tables-and-functions.md`
