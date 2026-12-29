# Make a field required for some document kinds only

**Asks like:** зробити поле обов'язковим лише для договорів, не пускать документ без проекта, обязательное поле только в некоторых шаблонах, щоб без центру витрат не можна було відправити
**In short:** to demand a field in some templates only, a rule blocks the document when the template is one of a list, the field is empty and there are values to choose.
**Not this:** the mandatory and read-only settings of a field -> `../directories/required-and-restricted-fields.md`.

## When it fits
One field matters for some flows (contracts, requests) but other documents with the same field must not stop.

## What is there already
- Mandatory fields and their limits -> `../directories/required-and-restricted-fields.md`.
- A rule can block a document -> `../documents/document-is-blocked.md`, `../automation/rule-conditions.md`.

## Ways companies took
Seen in one company: a blocking rule with three conditions - template in a list, the field empty, and the filter function of the field returns values.

## Ask first
- In which templates the field must be filled, and at which moment: at creation or before signing.
- What a person does when no value fits: the third condition exists so they are not stuck.

## Order
1. Fill the field in documents already in work, or exclude them.
2. Add the blocking rule on a test template; check a document with and without the field.
3. Extend the template list.

## Went wrong
- When the field was made mandatory on the attribute, documents of other flows could not be registered: a template cannot narrow the mark -> `../directories/required-and-restricted-fields.md`.
- When blocking starts before old documents are filled, work stops on them.

## How to see it works
A document of a listed template without the field is blocked with a clear reason; other documents pass.

## Records
- `../directories/required-and-restricted-fields.md`
- `../documents/document-is-blocked.md`
- `../automation/rule-conditions.md`
- `../directories/custom-tables-and-functions.md`
