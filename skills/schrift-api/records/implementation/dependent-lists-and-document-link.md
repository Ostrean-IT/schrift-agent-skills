# Lists that depend on each other, and a field that links documents

**Asks like:** щоб після проєкту пропонувались лише його черги, залежні довідники, в акте выбрать только договоры этого проекта, связать заявку с договором, ланцюжок договір - заявка - рахунок - акт
**In short:** a value chosen in one field narrows the next one through a table of pairs and a filter function; a later document points to the earlier one through a field of the "document" kind.
**Not this:** how to build a table and a function -> `../directories/custom-tables-and-functions.md`; how the document field behaves -> `../directories/document-attribute.md`.

## When it fits
Values form a tree (project -> stage -> object, budget section -> work section), or documents form a chain (contract -> request -> invoice -> act).

## What is there already
- Tables of pairs and functions that filter a field -> `../directories/custom-tables-and-functions.md`.
- A field that links to another document, filled by itself when one fits -> `../directories/document-attribute.md`.

## Ways companies took
Seen in one company: one table of pairs per level of the tree, a filter function per dependent field; a chain of documents linked by the document field, each later one filtered by the project and counterparty of the earlier one.

## Ask first
- The full tree of values with real codes; which level people really choose.
- For a chain: is a separate document needed at each step, or is a field in the card enough. A document created only to carry values into the next one was judged unneeded.

## Order
1. Build the lists, then the tables of pairs, then the filter functions.
2. Run each filter on real documents before moving data: count where the filter offers nothing.
3. Add the document field last, after the fields it filters by are filled.

## Went wrong
- When the field the filter compares with is empty, nothing is offered -> `../directories/document-attribute.md`.
- When a rule has to check a value inside the linked document, it cannot: rules see only whether the field is empty -> `../directories/document-attribute.md`.

## How to see it works
In a new document each dependent field offers only the values of the chosen parent, and the document field shows the earlier document.

## Records
- `../directories/custom-tables-and-functions.md`
- `../directories/document-attribute.md`
- `../directories/own-lists.md`
- `../documents/links-between-documents.md`
