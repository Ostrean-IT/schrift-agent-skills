# A person leaves or a position is cut: what stays open

**Asks like:** людина звільнилась - документи висять, скоротили посаду, кому передати справи, задачи на вакантной должности, хто тепер погоджує замість нього
**In short:** before ending an assignment, show what still waits for the position and ask who takes it; then find every place of the setup that still names the position.
**Not this:** the handing over itself -> `../people/hand-over-position-work.md`; a vacant position -> `../people/vacant-position.md`.

## When it fits
An employee leaves, a position is abolished or merged.

## What is there already
- Handing over a position's work -> `../people/hand-over-position-work.md`.
- What happens on leaving -> `../people/employee-leaves.md`.

## Ways companies took
Seen in one company: two people left without handing over; their open rows stayed on vacant positions.

## Ask first
- Who takes the documents and tasks; one successor or several.
- Where the position is named in setup: fields of counterparties, rows of tables, rules, templates.

## Order
1. List what still waits for the position.
2. Hand over to the successor -> `../people/hand-over-position-work.md`.
3. Replace the position by hand in templates, routes and rules that name it.
4. Then end the assignment or abolish the position.

## Went wrong
- When the replacing tick was taken off during handing over, counterparties and table rows kept pointing to the old position and new documents went to nobody -> `../people/hand-over-position-work.md`.
- When a position named as a recipient in setup is left empty, rules keep sending to it unless the rule skips vacant positions -> `../people/vacant-position.md`: warn about it at setup time.

## How to see it works
No open row waits for the old position; a new test document of each affected kind reaches the successor.

## Records
- `../people/hand-over-position-work.md`
- `../people/employee-leaves.md`
- `../people/vacant-position.md`
- `../people/abolish-or-merge-positions.md`
