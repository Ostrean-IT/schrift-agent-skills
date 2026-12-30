# A rule that sets who registers a document and in which journal

**Asks like:** щоб документ реєструвався сам, реєстрація має йти секретарю, різні журнали для різних типів, зробіть автореєстрацію після підписання
**In short:** The "Змінити документ" action sets the registration mode and the journal. It only prepares registration; with "Автоматично" the number is given once the document is signed.
**Not this:** register one document by hand -> `../registration/register-document.md`; who registers, set on one document -> `../registration/who-registers.md`.

## Where
- A rule step, "Дії" -> "Змінити документ" -> block "Реєстрація": "Власник документа", "Іншою посадою" (then "Виконавець", chosen from the positions of the journal) or "Автоматично"; field "Журнал реєстрації".
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
- A journal that fits these documents must exist -> `../registration/journals.md`.
- If the journal should depend on the organization or department, choose it by a formula.

## Already filled in
An empty mode or journal leaves the document's own value.

## Steps
1. Choose the mode.
2. Choose the journal or write the formula. If the formula finds several journals, one is taken; if it finds none, the document keeps its own journal and the rest of the action applies.
3. Save. Recalculate only if old documents need it -> `recalculate-rules.md`. This performs every action of the rule on old documents too, sending, numbering and removing unsigned rows included: try one document first.

## What it does not do
- It does not register at the moment the step runs.
- Reserving a number is not among these settings -> `../registration/reserve-number.md`.
- **Does not work when:** the document is already registered or its content is locked by signatures: the mode and the journal are not changed and the rule journal shows an error at every pass. Editing opened to people does not help, only editing opened to the position of the system bot.

## What happens by itself and to others
- **Cannot be undone:** with "Автоматично", a document already signed whose signatures do not block changes is registered as soon as its rules are processed, so recalculating old documents can number many at once. Registration also sends the route rows waiting for it, outward and СЕВ ОВВ ones included.
- A real change of the mode cancels the active registration task; after it only the performer of the new mode registers. With "Автоматично" on a signed document the task stays until the registration itself closes it.
- The setting is applied again on later passes, so a mode changed by hand is set back while the step applies.
- With "Автоматично", a document for which no journal is found fails to register when signed, and automatic registration is switched off on it.
- Registration by hand is refused until the rules of the document have been processed.

## Limits
While the company's automation is stopped, automatic registration does not run.

## Undo
Correct the rule, then set the mode on the document by hand. A number already given is not taken back by the rule -> `../registration/undo-registration.md`.

## Related
- `../registration/who-registers.md`
- `../registration/journals.md`
- `rule-changes-document.md`
- `stop-rules.md`
