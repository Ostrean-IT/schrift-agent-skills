# A rule that changes a document: fields, type, parties, tags, owner

**Asks like:** щоб поля заповнювались самі, тип документа ставився автоматично, правило має змінити відповідального, правлю вручну а воно повертається назад, контрагент з теми має додаватись сам, щоб тема формувалась сама
**In short:** A step can set the document's type, template, status, subject, description, fields, parties, tags or owner. It sets them again on later passes, so a manual correction of the same value is overwritten.
**Not this:** who signs -> `rule-signers.md`; who will register -> `rule-registers.md`; a change by hand -> `../documents/change-card.md`.

## Where
- A rule step, block "Дії": "Змінити документ", "Змінити теги", "Змінити власника".
- For incoming Вчасно documents there is also "Записати посаду в атрибут контрагента" (shown to companies with Вчасно).
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації". The rule itself then acts as the system, not as a particular person.

## Before you start
- Which values do people correct by hand? Leave those out, or make the step condition stop matching once the value is set.
- To change the owner of existing documents, count them first: their signature requests will be withdrawn.

## Already filled in
"Додавати контрагентів, названих у темі документа" adds only when switched on.

## Steps
1. "Змінити документ": choose only what must change. "Очистити" empties a field instead of setting it. The subject can be built from text and data: type "/" in the field and pick a system field or your own attribute.
2. For a new template choose whether to replace values from the previous template and values entered by hand ("Замінювати значення, внесені вручну").
3. For incoming Вчасно documents that must belong to your signer, take the owner by the formula "Наш підписант Вчасно за email"; general mailboxes are excluded with "Не визначати власника за email" in the Вчасно integration settings. "Записати посаду в атрибут контрагента" fills an empty attribute, adds to one that takes several values, and never overwrites a filled single one. Choose an active counterparty attribute that holds positions; if the list offers none, create it first. Without one the web drops the action on saving, the API answers "Оберіть атрибут, що зберігає посади контрагента".
4. Save. Recalculate only if old documents need it -> `recalculate-rules.md`. This performs every action of the rule on old documents too, sending, numbering and removing unsigned rows included: try one document first.

## What it does not do
- "Сторони": counterparties are only added, never removed; one removed by hand is added again. The subject search matches the short name as whole words, can hit a common word by chance, and does not work in an encrypted company.
- A template is changed only on a draft that is not an inter-company document. A type that does not fit is skipped while the rest of the step applies.
- **Does not work when:** the document is registered or its content is locked by signatures: the subject, description, journal and registration mode are not changed and the rule journal shows an error at every pass; a new type or template is skipped without a note. Editing opened to people does not help, only editing opened to the position of the system bot, in whose name rules act.
- Registration does not protect the rest: additional attributes (whatever their editing conditions), tags, parties, the custom status and the owner are still changed.
- A custom status does not change the main one: only "Відхилити документ" makes a document "Відхилено" -> `rule-runs-plan-or-deletes.md`.

## What happens by itself and to others
- **Cannot be undone:** a new template on a draft works as a change by hand: with replacing of previous template values, which is preset, unfinished signing and mailing rows of the old template are deleted, on every draft the step matches; its files may stay beside the new ones -> `../documents/change-document-template.md`.
- **Cannot be undone:** "Змінити власника" also works on signed and registered documents; unanswered signature requests are withdrawn and are not restored; the open registration task is cancelled (a fully signed unregistered document gets a new one).
- **Sends a message:** the new owner is notified.
- If the card itself is signed, a new subject or description can break the signatures -> `../signing/signatures-after-change.md`.
- A tag removed by hand returns while the step adds it.
- Changed values can make other rules match.

## Limits
One failed action does not stop the others.

## Undo
Switch off or correct the rule first, then correct the value by hand; otherwise the rule writes it back. Turning the rule off does not restore the old values. Stop the rules for one document -> `stop-rules.md`.

## Related
- `manual-change-and-rules.md`
- `../documents/change-owner.md`
- `../documents/tags.md`
- `rule-conditions.md`
