# A ready signing and distribution route in a template

**Asks like:** щоб у кожному договорі одразу були погоджувачі, задать маршрут в шаблоне, чому документ за шаблоном нікуди не пішов, додати підписантів у шаблон
**In short:** Rows set in the template appear in every new document made from it. Having them there sends nothing at creation: signing rows need "Автонаправлення" or a send by button, distribution rows go at registration.
**Not this:** signers that depend on amount, department or counterparty -> `rule-signers.md`; one document only -> `../signing/add-signer.md`.

## Where
- Template card, blocks "Процес підписання" and "Розсилка та резолюції".
- API: `CreateTemplatePlanItem`, `UpdateTemplatePlanItem`, `DeleteTemplatePlanItem`, `ListTemplatePlanItems`.

## Who can
The owner, an administrator, the role "Управління довідниками" or a custom role with the right "Шаблони та типи документів".

## Before you start
Know who signs and in what order -> `../signing/order-and-stages.md`.

## Already filled in
Signing rows of a template have no "Термін підписання" field: a term by days is set in an automation rule row.

## Steps
1. In "Процес підписання" add visas, approvals, signatures and their stages.
2. In "Розсилка та резолюції" add who gets the document for work or information: these rows start only at registration -> `../documents/send-after-registration.md`.
3. To hide a block from those who create documents, use its "Візуалізація розділу у формі створення документа" switch. The hidden rows still get into the document and work.
4. Try it on one document before telling everybody.

## What it does not do
- A template has no auto-sending switch. To start routes by themselves turn on "Автонаправлення" on each document, or make a rule with the action "Запустити автонаправлення" (it starts once) -> `rule-sends-and-assigns.md`.
- A program creating a document from the template must put the route rows into its request to get them.

## What happens by itself and to others
- The author of a new document may change the preset rows before sending. In a row protected in the template, a distribution row included, the recipient cannot be changed and the row cannot be deleted without "Особливі права в документах".
- Changing the route reaches only documents created later. Existing documents keep their rows.
- Changing the template of a draft document replaces its unfinished template rows -> `../documents/change-document-template.md`.

## Limits
A signer who is required on every document whatever the template -> `../signing/mandatory-approver.md`.

## Undo
Delete the row on the template card; restore it by adding it again. Documents already created are unaffected.

## Related
- `../signing/auto-sending.md`
- `../signing/inform-or-execute-row.md`
