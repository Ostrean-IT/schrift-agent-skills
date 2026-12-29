# A rule that fires when a person is appointed to a position

**Asks like:** новий співробітник має отримати накази на ознайомлення, дати документи новому бухгалтеру, после назначения ничего не пришло, правило само вимкнулось, "Одержувач дії не має доступу до закритого документа"
**In short:** A rule with the trigger "Нове штатне призначення на посаду" gives the newly appointed person the chosen documents. Above 100 documents it switches itself off and the person gets nothing.
**Not this:** hand over the former employee's work -> `../documents/hand-over-documents.md`; signatures when a position changes hands -> `../signing/new-person-on-position.md`.

## Where
- "Правила автоматизації" -> a rule with the trigger "Нове штатне призначення на посаду"; "Для яких призначень спрацьовує"; button "Порахувати".
- API: `CreateAutoRule`, `GetAutoRuleObjectsCount`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- Narrow the step conditions until "Порахувати" shows no more than 100 documents.
- Set it up before the appointment: this rule does not run on document changes or on an ordinary recalculation. For a person already appointed, open the documents by a document-trigger rule and recalculate it (`rule-access.md`) or by hand.

## Already filled in
Without conditions on the position the rule fits any position.

## Steps
1. Choose the trigger and, if needed, which positions.
2. Set the steps: which documents, and what to do (access, information, execution, signing). Name the newcomer by the formula "Призначена посада": such an action is sent at once, without a stage, to that position only; an action naming others goes to them. The formula works only for who performs or receives, not in "Фільтр значень (за формулою)" or for a journal ("Атрибути «Призначена посада» можна використовувати лише у формулі виконавця або одержувача").
3. Press "Порахувати", then make the rule "Активне".

## What it does not do
- "Для яких призначень спрацьовує" tests only the appointed position, its department and organization; documents are chosen by step conditions. Mixing them is refused: "Атрибути «Призначена посада» використовуються лише в умовах тригера …". Exception: a step condition may compare a signer with the appointed position.
- Another trigger cannot be set while the rule uses that position: "Формула «Призначена посада» працює лише з тригером … Приберіть її з дії або поверніть тригер." Look in the step conditions too, not only in the actions.
- It fires when the position's staff holder becomes another person, also on a vacant position and on a future date when it comes. It does not fire for acting or assistant appointments, or for a new period of the same person.
- Deleted documents are not taken.

## What happens by itself and to others
- **Opens access:** the appointed person receives whatever the steps do, with a message about it.
- **Cannot be undone:** the results are one-way: later passes do not remove them, even if the condition stops holding or the rule is switched off; close them by hand.
- If the count at an appointment exceeds 100 (or there are too many documents to check), the rule becomes "Неактивне", those who may edit rules get "Правило автоматизації деактивовано", and that appointment is not caught up later. Editing an active rule above the limit saves and switches it off; switching it on is refused.
- "Одержувач дії не має доступу до закритого документа." in the rule's journal: the document is closed to new participants, so the newcomer got nothing from that action, and the rule does not try again for this appointment. Giving access by hand is refused too ("Неможливо надати доступ новому учаснику") while it is closed. Somebody closed it on purpose, so ask the owner of the document first; with their consent it is opened to new participants through the API (`UpdateDocument`, `DenyNewAccess` false), then give the access by hand.
- A document whose rules are stopped gets it after its rules are started again.

## Limits
No more than 100 documents per appointment, added up over the steps: a document that fits two steps counts twice, a step without conditions counts every document. When too many have to be looked through, "Порахувати" and switching on answer "Забагато документів для перевірки: …": narrow by template, type, status, journal or tag. Check after changes that the rule is still "Активне".

## Undo
Switching the rule off takes nothing back. Close access -> `../documents/close-access.md`; recall rows -> `../signing/recall-from-signing.md`.

## Related
- `create-rule.md`
- `why-rule-did-not-work.md`
- `../registration/journal-readers.md`
