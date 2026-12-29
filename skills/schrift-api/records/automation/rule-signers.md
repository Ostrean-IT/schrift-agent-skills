# A rule that adds signers and approvers

**Asks like:** щоб юрист додавався сам залежно від регіону, директор тільки для сум понад мільйон, подписант по подразделению автоматически, чому рядок не на тому етапі, з'являється п'ять рядків замість одного юриста, підписант сам зник з маршруту
**In short:** A rule action plans a visa, approval, signature or stamp for people picked by a formula. When the rule changes a signer on a row already running, that request is recalled.
**Not this:** the same signers in every document of one kind -> `template-route.md`; send for work -> `rule-sends-and-assigns.md`.

## Where
- Rule step, "Змінити", block "Дії": signing types, "Печатка", "Групове підписання", "Спільне підписання".
- API: `CreateAutoRuleStepPlanItem`, `UpdateAutoRuleStepPlanItem`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Правила автоматизації".

## Before you start
How the person is found: a fixed position, the document owner, a lookup by a shared attribute (the lawyer of the counterparty's region), a table or function, department chains, the counterparty's "Основний" contact.

## Already filled in
The signing term is "Не встановлений": the company's default applies.

## Steps
1. Add the action and who signs; one row per person found, or one for all with "Альтернативне виконання".
2. "Лише один результат" keeps one of several, always the same: the "Основний" contact, otherwise the first by name. "Виключати вакантні посади" skips a position without a staff or acting employee (an assistant alone does not count); the unsigned row of a position that became vacant goes at the next pass.
3. "Пропускати дію, якщо отримувача не знайдено" skips silently; without it the rule log shows a setting error. A formula may have its own condition: if it fails, the action is skipped without an error and its unsigned row goes at the next pass.
4. "Алгоритм етапу" places the row: "Поточний" (with the last stage), "Наступний" (a new one), "За кодом підписанта" (with signers of the same company code), "Не встановлений" or "Захищений" (your number; protected is not shifted). A position already planned for signing is not added twice: the action takes over its row. "Зберігати раніше запланований підпис" (off by default) leaves a row planned by another rule action as it is; a row added by hand is still changed.
5. "Термін підписання" gives days per signer. "Додавати, якщо на посаді інший працівник": when the previous holder has signed, the new holder gets a row at the next change of the document; the old signature stays. "Погодження" has "Запропонувати замінити файл на PDF для Вчасно" (companies with Вчасно, off by default): the approver may replace the main file with a PDF -> `../files/replace-with-pdf.md`.
6. For the counterparty, the "Основний" contact of each party gets its own row. A search of all contacts by conditions with "Лише один результат" gives one for the whole document, the main contact first; no suitable contact, no row.
7. Ready formulas: "Усі контакти за заданими умовами" where the contact's counterparty is the one in "Сторони" and the contact is "Основний", or "Має email"; "Усі посади за заданими умовами" where the organization is the one in "Сторони", with "Лише один результат". The same formula in "Фільтр значень (за формулою)" keeps a manual replacement inside that list. "З ієрархією вниз" takes a department with all below it, "З ієрархією вгору" the line above it.

## What it does not do
- **Does not work when:** the document is registered: a rule can no longer add, change or remove visas, agreements, approvals and signatures of its stages. It still adds work, information and access rows, creates tasks, and asks for a signature through "Направити документ".
- A signer added as its own action is only planned: nobody is asked until auto-sending runs on the document ("Запустити автонаправлення" in a rule, or by hand) or a person sends it. A signature type chosen inside "Направити документ" is asked at once, without a stage.
- A new term or comment alone does not reach an existing row; a new stage does only with "Захищений".
- A rule row has no "Високий пріоритет" and no recall after the deadline: set them in the document.
- While rules work in the document, the screen offers no deletion of a rule's row -> `manual-change-and-rules.md`.
- "Фільтр значень (за формулою)" limits whom a user may pick by hand in that row, not whom the rule puts in. "Формула лише за значенням основного поля доступна лише в дії підписання": the action is no longer a signing one, so clear "Лише за значенням основного поля" there.
- The rule does not change closed rows or rows of an inter-company document.

## What happens by itself and to others
- When the sum or another condition no longer fits, the unsigned row goes by itself at the next pass and its request is recalled. A signed row stays, and nothing goes while mandatory fields are empty.
- **Cannot be undone:** if that row was the last one still to sign, the document goes to registration, by itself with "Автоматично" - if it already has a signature or a seal, or is incoming. Approvals and reviews alone never register it.
- A vacant position named in a formula still gets a row unless excluded; an inactive one is a setting error.
- A row's stage may differ from the rule's: an earlier row of the same person was reused, or the stage was moved behind signatures already given. With stage control on, an unsigned row already at or after the last signed stage keeps its stage when the rule gives a lower one: no signature is cancelled for that. The rule log shows who made it.
- **Cannot be undone:** "Скасовувати підписи, щоб зберегти етап" (only with stage control on and "Алгоритм етапу" "Не встановлений" or "Захищений", off by default) cancels signatures at later stages, once for a row; the signer and the owner are notified, and auto-sending goes on if it was running.

## Limits
"Скасовувати підписи, щоб зберегти етап" cancels nothing in a registered document, when a later signature is already in Вчасно or ПТАХ or belongs to an inter-company document, or when it shares a signature file with an earlier one.

## Undo
Change the action back; unsigned rows follow at the next pass, given signatures stay. With the rule off they go too, but not while no document rule is active (`stop-rules.md`). Cancelled signatures do not return.

## Related
- `../signing/order-and-stages.md`
- `manual-change-and-rules.md`
