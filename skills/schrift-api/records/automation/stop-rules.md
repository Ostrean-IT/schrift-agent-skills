# Stop automation: for one document or for the company

**Asks like:** правила масово щось поламали, зупиніть автоматизацію, отключить правила на одном документе, чому банер що автоматизація зупинена, як запустити назад
**In short:** Stopping pauses further automatic actions; it does not undo anything already done. After the start, waiting work runs.
**Not this:** switch off one rule -> `create-rule.md`; undo what a rule did -> `recalculate-rules.md`.

## Where
- One document: "Деталі" -> "Додатково" -> checkbox "Автоматичне використання правил автоматизації".
- Company: "Правила автоматизації" -> "Зупинити автоматизацію" / "Запустити автоматизацію".
- API: `StopDocumentAutoRules`, `LaunchDocumentAutoRules`; company: `UpdateAutomatedProcessesWorking`, `GetAutomationStopSummary`.

## Who can
- Company: the right "Правила автоматизації" (by default the owner, an administrator, the role "Управління довідниками").
- One document: its owner or whoever may assign tasks to the owner, or a position with "Особливі права в документах" (by default the owner and administrators). With the company setting "Увімкнути контроль етапів та правил" only the latter.

## Before you start
Find which rule does the harm; after a document stop, remember to start it again.

## Already filled in
The checkbox is ticked (rules work).

## Steps
1. Company: press "Зупинити автоматизацію", confirm "Змінити стан автоматизації?".
2. Correct or switch off the rule. Switching off by itself takes nothing back at that moment: its tasks (deleted), unsigned rows and access go only when rules next run on that document, and a document nobody changes may never get that run. If it was the last active document rule, nothing goes until one is active again. So check each document and close the remaining access by hand -> `../documents/close-access.md`. Not reversible: if the unsigned row that goes was the last one to sign, a document that already has another signature or a seal (or is incoming) goes to registration, and with "Автоматично" gets its number: add the right signer by hand before the start.
3. Press "Запустити автоматизацію". If the window "Запуск автоматизації" opens, read why it stopped and use "Деактивувати правила зі зведення" for the guilty rules.

## What it does not do
- Company stop pauses rules, auto-sending, automatic registration, recall of overdue signatures, outgoing СЕВ ОВВ and inter-company rejections.
- **Another way:** documents still go out while the company is stopped: sending and signing by hand work, and a document created with "Автонаправлення" on sends its first stage at once.
- A document stop affects only that document, and only its rules: auto-sending and automatic registration already set on it go on.
- Neither removes rows, access, tags, blocks or tasks that rules already made at that moment. They can go later: updating a stopped document by its icons or ticking the checkbox again removes what the rules, as they are then, no longer want; signatures given stay. What was already being processed at the moment of the stop may still go out.

## What happens by itself and to others
- Everyone sees a banner about the company stop. The system can stop it itself when rules keep repeating a change, for example one action changing the same document ten times within five minutes. People's own changes and appointment rules do not count.
- After such a stop "Журнал правила" of the guilty rule shows the reason; a loop left in place stops automation again soon after the start. A typical cause (not verified, from the help center): two actions give one position both a signature and an approval.
- A document stop is recorded in its history and the owner is told; rows made by rules can then be edited and deleted by hand, and a block can be lifted by a position with "Особливі права в документах".
- While the company is stopped, a document changed meanwhile (just signed, for example) cannot be registered by hand either: its rules have to run first.
- After the start, queued work is processed. A document waiting with "Автоматично" is registered then: with the date already set in it if that is not before the last signature or in the future, otherwise with the day of processing, not the day of signing. Where "Дозволити встановлення будь-якої дати та номера реєстрації документа" is on, it gets the date of the last signature, unless its number is reserved. Restarting a document runs its rules at once: rows you deleted and values you changed can return. Missed appointment rules of that document are caught up.
- The update icons in a document run its rules even while that document is stopped (not while the company is: the run then waits for the start), and so does recalculating one chosen rule, also from the rule or the list -> `recalculate-rules.md`.

## Limits
While the company is stopped, the recalculate buttons are unavailable. After switching a harmful rule off, never choose that rule in a recalculation: a chosen rule runs even when "Неактивне" and would send again.

## Undo
Start again; what rules did before the stop remains.

## Related
- `manual-change-and-rules.md`
- `why-rule-did-not-work.md`
- `../documents/document-is-blocked.md`
