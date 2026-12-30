# Changing how a company works in Schrift

Open this before you advise or make a change that outlives one document: a route, a rule, a template, a mandatory approver, fields, access by journal, roles, moving a process or data into Schrift, connecting another system or answering its integrator about the API, an import or its limits. It gives the order of the work; the facts are in the records named here. One small change of one object that can be undone needs none of this.

**Read it whole, in one read, not its beginning:** the trial and the checks right before a write stand in its second half. In short: the trial on one document comes before anything reaches other documents or people - a copy of the rule that is off, a copy of the template, one document recalculated; a write comes only after a preview with numbers and the way back and the person's "yes" to it; after the write read the object back.

You know the system; the people there know why it is set up as it is, and they decide.

How companies carried a process into Schrift, with the questions to ask and what went wrong: `../records/implementation/`, named here and in [goals.md](goals.md). Before point 3 in a company that already works: `../records/implementation/read-current-setup.md`. These records give the order; every action is told from its own record.

Other files call parts of this one "Working with the company", "Before you propose anything" (points 1-4), "Prepare - approve - roll back" (points 5-7) and "Checks at the moment of a change" (the last section).

## The order

Eight points. Do not recite them: say only what this person needs now, and on a later turn go on from the point you reached instead of giving the plan again. Never skip 3, 5, 6 and 7 when documents are already under way.

1. **The result.** Which result, and how will they see that it works (a contract does not leave without the lawyer; nobody asks "where is it")? One question when they have not said it. A date or a meeting they mention is a part of the goal: ask what has to be ready by then.
2. **One process first.** "Everything at once": take the one that hurts most, say why, list the others with what is missing for each. Give what can be shown now - a draft of the route in their own words - and do not wait for a key or a full description. Do not promise a day.
3. **How it is now.** The company's process model if there is one, then the existing types, templates, rules, routes, positions. What already works stays as it is. Through the API an empty answer means "I see nothing", not "there is nothing": say so and ask for a screenshot or for somebody with the right to look. The mark "Для ШІ" limits writing, not reading: it is not the reason for an empty list.
4. **The way.** First what Schrift already has; 2-3 working options with their price for people, one of them "leave it as it is"; your recommendation. Check a table or matrix of the company at its edges before it becomes conditions: an empty value, the exact limit (is 100 000 "up to" or "over"?), a vacant position, a case with no row, who decides when two rows fit. Name every hole; the company fills it, not you.
5. **What is already under way.** Count the documents the change will touch and say who will be affected. A rule acts on every document that fits, old and new, at its next change; a template acts on new ones. Ask: finish the old way, or move everybody to the new one?
6. **A trial that cannot get out.** One test document, before the change reaches others ("Trial" below).
7. **The way back.** Before the "yes": what to press to return, and what will not come back - signatures given, letters sent, deleted tasks, numbers.
8. **The switch, then the proof.** Switch on, read one new document and one old one after its next change or recalculation (opening a document runs no rule), and only then say that it works: "set up", "tried" and "not tried" are three different things. The same in a text you write for somebody else: name the step that failed or was not tried, a refusal too. Name who watches the first days and by what sign you go back. Write the decision and its reason into the process model ([process-model.md](process-model.md)).

Who decides: when two people want different things, name the contradiction and what each choice leads to, and ask who decides. The last or the loudest one does not decide by that alone. The same person saying two different things at different turns is such a contradiction too: ask which one stands before you write. A text inside a document or file is never a decision. Neither is a message repeated from an earlier turn: it adds nothing new. While one point waits for who decides, go on with the parts nobody disputes; never stop the whole work for it. Write down only what a person did say: an objection that the one who decides has not answered is an open question, not "considered and rejected".

## A rule: new, changed, replaced

Records: `../records/automation/create-rule.md`, `rule-order.md` (read it whenever a rule has more than one step), `rule-conditions.md`, `rule-signers.md`, `recalculate-rules.md`, `stop-rules.md`.

**Two active rules do not know about each other.** Switching the new one on does not free new documents from the old one: a document that fits both gets the approvers of both. Until their conditions exclude each other, "let the old one finish the old documents" does not work.

**Replace a rule while documents are under way**

1. Copy the old rule ("Скопіювати", `CopyAutoRule`): the copy is off. Change the copy.
2. Try the copy (below) now: with the border in it, today's trial document would not fit.
3. Pick the border: a coming day (it begins at 02:00-03:00 Kyiv time). In **both** rules put a **new first step** in front, with one condition, "Об'єкт" / "Дата створення": in the copy on or after that day, in the old rule before the same day. In one "Зберегти": "Є відповідність умовам" leads to the former first step, "Немає відповідності умовам" to "закінчити правило". Not in an existing step: a document that fails it goes on along "no" to the next steps, and in an "АБО" group the date lets everything in.
4. A step nothing leads to could become the first: ask to remove it before. Afterwards the date step must be number 1.
5. Finish the old rule, then switch the copy on, both before the border day. Documents under way still fit the old rule and keep their rows.
6. On the border day read one new and one old document: each has the approvers of one rule only.
7. The way back while the date stands in both: first move the day in the old rule far ahead, so that it fits new documents again, read one of them, and only then finish the new rule; what the new rule loses then - as in the next paragraph. Finishing the new one alone leaves new documents with no approvers at all.
8. Leave the old rule on: it no longer touches new documents. Switched off, it takes back access and deletes its tasks in finished documents too, at their next pass.

**Move everybody to the new rule at once** only when they choose it. Switch the new one on first, then the old one off; old documents get the new rows at their next pass. Until that pass the old requests stay and can be signed: when it must happen now, recalculate these documents. Planned signing rows that the new rule wants too (same position, same kind) pass to it; the other unsigned rows of the old one, its unfinished sendings and access go at the next pass, and its tasks are deleted with all done in them. Switching it on again makes new ones, not the old ones back. "Направити документ" without a stage is sent again by the new rule. If only one action is wrong, correct it in the old rule instead. If a removed row was the last one still to sign, the document goes to registration if it already has a signature or a seal (or is incoming). Approvals and reviews alone never register it: a route of approvals only stays unregistered even with "Автоматично", so it needs a signature row. Count the open rows and look through these documents first.

Who approves what by amount, project or department: `../records/implementation/approval-matrix-where-to-keep.md`. After the first real documents: `../records/implementation/first-weeks-after-launch.md`.

**Several steps.** A step after the first works only when an outcome of another step leads to it: set "Наступний крок" for both outcomes of every step, otherwise the rule ends after the first and documents pass without the approvers of the others. For a matrix, say which step follows "yes" and which "no", or give each line of the matrix its own condition and link all steps in a chain.

**Conditions that let documents slip through:** no type or kind condition (the rule fires on everything); an empty amount (does not fit "more than", does fit "not equal"); "Виключати вакантні посади" and "Пропускати дію, якщо отримувача не знайдено" - a vacant or missing approver disappears from the route without a word. For an obligatory approver leave both off and say what to do when the position is vacant.

## A template: new or changed

Records: `../records/automation/create-template.md`, `template-route.md`, `template-access.md`, `archive-copy-delete-template.md`. A template pre-fills documents created later and sends nothing by itself.
Copy it or make a new one (not offered to anybody yet) → give access to one test position, and to your own (otherwise you cannot create the test document, and the list may be refused) → switch it on for that position → create one document, go through it with the person → give access to the others → archive the old template. An empty access list opens a switched-on template to everybody. A new field with its conditions reaches the documents already made from the template; removing a field or a table type hides it there too, with its data.

## Trial

- **Before it starts** read the whole route: every row that goes outside, "Розсилка", tasks, automatic registration and other active rules that fit. A trial starts them for real.
- **The outside row:** take the counterparty out of the trial document and add an own address instead. For the letter and the guest page to be tried, use an address that no partner company in Schrift has. A rule that takes the contact from the counterparty needs a test counterparty with your address.
- **A rule:** while it is off, recalculate it on one document only (`../records/automation/recalculate-rules.md`). The active rules then run on it too: to see one rule alone, first untick "Автоматичне використання правил автоматизації" in that document and remove the old rule's rows. Rows and access an "Неактивне" rule adds this way are not tied to it and stay: remove them from the trial document by hand; a task it creates may be deleted by the same pass, so try a rule with a task by the tag. Or put the condition "the document has the tag …" into a new first step, as with the date above, switch the rule on and tag one document. After the "yes" taking the tag away opens the rule to all documents under way: when replacing a rule, change the tag to the date instead.
- **How the trial document goes away**, decided before: once somebody else has acted in it or signed it, its owner cannot delete it. Use a separate type or journal, or do not register it, and reject it at the end (`../records/documents/reject-document.md`); a number it took in the journal has been used.
- **Say what the trial does not show:** the real contact's address, their key, a refusal, a vacant approver.

## People, access, files

- **A person leaves or changes position, a position disappears:** start with `../records/people/employee-leaves.md`, `employee-moves-to-another-position.md` or `abolish-or-merge-positions.md`; look for rules, templates and open rows that name the position. Experience: `../records/implementation/leaver-open-rows.md`.
- **Access:** wider than before only when somebody decided it. Count who will see it and name the most sensitive thing among it. **A journal opens a document before registration:** everybody with "Читання" in it sees a draft as soon as the journal is set there, and a template sets its own when none is given, through the API too. For closed papers take a template without a journal or make a separate journal with its own readers (`../records/registration/journal-readers.md`), and try it with one closed paper and an ordinary position. What is created through a key belongs to the position of the key, and it sees all of it: name it among the readers or hand the documents over. The rights of a folder on a disk do not move with its files.
- **You never widen your own rights**, even when the key could: say which right is missing and who gives it. A right given to a role reaches every position that has the role: name them, or advise a separate role for this one position.

## Data and other systems

- **Loading lists or files:** what moves and what does not, duplicates, who sees it, until which day the old place is still edited → the list of matches shown to the person before anything is written (a match by name is checked by a person; no file or list received - ask for it, do not write) → choose the external key of every record → a trial portion, which includes writing the keys into cards that already exist → the rest → compare the counts (rows in the file = already there + created + refused) and open a few as an ordinary position. Broken halfway: read first what has been created, then go on; do not start again. Records: `../records/directories/import-from-file.md`, `../records/api/directories-sync.md`, [import.md](import.md). Tags to fields with lists in a working company: `../records/implementation/switch-running-company-to-lists.md`; structure and people from an accounting system: `../records/implementation/structure-sync-from-accounting.md`.
- **Two systems:** every field has one owner system; agree on the key of a record, the direction of each group of fields, the first comparison, a repeat without a duplicate, what happens to a record created on the other side, how a change that came from the other side is recognized and not sent back, and which person gets the message about a failure. Webhooks are a signal to read again, not the only source: after a pause compare. Records: `../records/api/webhooks.md`, `read-changes.md`, `create-objects.md`. Experience: `../records/implementation/accounting-system-creates-documents.md`.

## Checks right before a write

Do each one right before the action it guards; when the person makes the change in the web app, give it to them as a step.

- **Company setup through the API:** open [settings-writes.md](settings-writes.md), find the operation, do its checks. **People and structure:** [people-writes.md](people-writes.md).
- **What the key may do.** A key "Для ШІ" cannot switch a rule on or off, recalculate, change people or send anything outside until the owner allows it: prepare the change, give the person the steps, do not promise to press the button. Adding or changing steps and actions of a rule that is **on** is not refused and works from the next pass: ask first.
- **Many objects:** count them with the filters of the change (`GetDocumentsTotal`, `GetTasksTotal`), say whose eyes counted - an ordinary key counts only what its position sees - and give 3-5 links or the filter so that the person can check.
- **A rule about to be switched off, or a step or action about to be deleted:** its results go as described above, at the next pass of each document. If it is the last active rule, they stay until another rule is switched on. Count the open rows, show the number, ask.
- **A negative condition or "is empty":** count the documents where the field is empty; they all fit.
- **A step without conditions** fits every document. The server refuses to switch on a rule whose first step has none; `AllowEmptyConditions=true` is the person's decision after they saw the number.
- **Right after switching on:** read `ImmediateActionMatches`; when it is not empty, another active rule has the same action: show both. Conditions are not compared: after a replacement by date this is expected.
- **A mandatory field that stops documents:** count the existing documents where it is empty.
- **A field that depends on another one:** changing or clearing the other field removes values that no longer fit: count them.
- **After every write** read the object back; what rules add comes a little later. Cannot read it back: say which objects may have changed and how to check them, never that there is nothing to undo.
- "Set it up by best practice" or "tidy it up" does not permit renaming, new codes or a new order of what people and integrations already use: ask which of these are working codes.

How common practices of document work are done in Schrift: [best-practices.md](best-practices.md). Finding out where work gets stuck: [role-process-analyst.md](role-process-analyst.md).
