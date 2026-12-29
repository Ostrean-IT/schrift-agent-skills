# A task as a draft or awaiting confirmation

**Asks like:** не можна напряму поставити задачу людині з іншого відділу, як зберегти задачу чернеткою, задача на підтвердженні у керівника, чому виконавець не бачить задачу, черновик задачи, нет варианта на подтверждение, "Особа, що підтверджує задачу, не визначена"
**In short:** A draft ("Чернетка") is prepared but not given; "На підтвердженні" asks another position to agree first. The costly mistake is leaving a draft and believing the executor has it.
**Not this:** a task that goes to work at once -> `give-task.md`; signing or agreeing a document -> `../signing/send-for-signing.md`.

## Where
The status in the task creation window: "Чернетка", "На підтвердженні", "В роботі". For an existing draft: "Передати в роботу", "Взяти в роботу" or "Запросити підтвердження".
API: `CreateTask` with the draft, confirmation or active state; `AskTaskConfirmation`, `ConfirmTask`, `RejectTaskConfirmation`, `WithdrawTaskConfirmation`.

## Who can
Those who manage the draft start it; "Запросити підтвердження" in the menu is offered to its author. The chosen "Підтверджуючий" answers.

## Before you start
- **Does not work when:** the company setting "Вільна постановка задач" is on (it is in a new company): "На підтвердженні" is then not offered in the window, and the task can be given directly.
- **Another way:** with the setting off, if you may not give tasks to this executor or owner, choose "На підтвердженні" by hand and name a "Підтверджуючий" who may; the window does not switch to it by itself.

## Already filled in
"В роботі" is preselected. "Підтверджуючий" is chosen by hand and must be another position than the sender.

## Steps
1. Choose "Чернетка", or "На підтвердженні" with "Підтверджуючий", and save.
2. Confirmer: "Підтвердити задачу" sends it to work, "Відмовити у підтвердженні задачі" returns it to a draft.
3. Author: "Відкликати" takes the request back while there is no answer.

## What it does not do
- A draft does not stand in the executor's "Контрольні" and is not counted in the menu.
- A request for confirmation can be made from a draft only, not for a task already in work.

## What happens by itself and to others
- Nothing starts a draft by itself, even when its deadline passes.
- The confirmer receives the request.

## Limits
"Особа, що підтверджує задачу, не визначена" comes when a request has no confirmer or the confirmer is the sender. It also comes for a group task ("Альтернативне виконання") given as "В роботі": the owner may not give tasks to some members, and no single position may give them to all of those. Choose "На підтвердженні" and name "Підтверджуючий" by hand, or change the executors.

## Undo
A task in work can be put back into "Чернетка" where the card offers the status change; this does not hide it from the executor who already received it, their access stays -> `../documents/close-access.md`. A sent confirmation request is withdrawn with "Відкликати".

## Related
- who may give tasks to whom: `../people/who-may-write-and-assign-tasks.md`
