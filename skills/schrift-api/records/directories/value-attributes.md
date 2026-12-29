# Data stored with a value of an own list, dependent lists

**Asks like:** залежні списки область і місто, как сделать чтобы список зависел от другого поля, у проєкту свій керівник і бюджет, правило за властивістю значення довідника, підставити поле за вибраним значенням
**In short:** Values of an own list can have fields of their own (a city - its region, a project - its manager). Filters, rules and formulas read them through the document field.
**Not this:** the list itself -> `own-lists.md`; a lookup table for rules -> `custom-tables-and-functions.md`.

## Where
- "Адміністрування" -> "Автоматизація" -> "Користувацькі довідники": the card of the list, block "Атрибути значень:"; then fill them in at each value.
- API: `CreateCustomDictionaryValue`, `ImportDictionaries`.

## Who can
Those who may change own fields and lists -> `own-lists.md`.

## Before you start
The list exists and a document field uses it.

## Already filled in
none

## Steps
1. In the card of the list create an attribute of its values or attach an existing one; one attribute can serve several lists.
2. Fill it in at every value (the "Атрибути" icon in its row); it is saved at once.
3. Dependent list: on the dependent document field (city) set "Фільтр значень (за формулою)": the region of the city equals the region field of the document.
4. To write the data into the document, use "Заповнювати за формулою" on the receiving field -> `own-fields.md`.

## What it does not do
- An attribute of values cannot be a link to a document. Its kind is fixed: a document field cannot be turned into one, nor back.
- Data of values is read in rule conditions, recipients, journal choice, value filters, fill formulas and in filling table rows. It is not available in functions, recipient groups, mailings, template conditions, or in who may edit a field and when.
- Changing the data of a value does not change documents already filled in; new choices and later rule runs use the new data.

## What happens by itself and to others
- **Opens access:** every employee of the company receives the data of all values, whatever fields they may see: do not keep pay rates or other confidential data there.
- When the parent field changes, a dependent value that no longer fits is erased; if a single value fits, the card fills it in by itself.

## Limits
none

## Undo
Detaching an attribute from the list hides its data and keeps it; attaching it again brings the data back.

## Related
- `own-lists.md`
- `required-and-restricted-fields.md`
- `../automation/rule-conditions.md`
