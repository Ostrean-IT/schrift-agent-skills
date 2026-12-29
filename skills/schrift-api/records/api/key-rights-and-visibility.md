# What a key sees

**Asks like:** інтеграція має бачити всі документи компанії, що бачить ключ, бот должен отвечать только тем, что видит сотрудник, чому програма не бачить документ, бот отримує відмову через вакантну посаду, два ключі однієї посади бачать різне
**In short:** A key sees what its position sees, with the roles and access level of the assignment it was made for. Giving a program more means giving rights to the position, and a right that reads everything reaches all company documents for anyone who holds the key.
**Not this:** making a key -> `get-key.md`; stopping one -> `revoke-key.md`.

## Where
- Rights of the role of the key's position (see `../people/create-role.md`).
- API: `GetCurrentAssignment` shows the position and roles of the key; the headers `X-Act-As-Position-Ids` and `X-Without-Access-Verification-Mode` belong to reading requests.

## Who can
The rights "Super Admin API" and "API лише ActAs (читання очима посад)" are added to a role by the staff owner; if all staff owners have not signed in for 7 days, by anyone who may change roles.

## Before you start
Prefer a separate position with only the rights the program needs.

## Already filled in
none

## Steps
1. Ordinary case: give the position the roles and template access it needs.
2. **Opens access:** for a program that must read all company documents, add "Super Admin API" read level to its role and send the header `X-Without-Access-Verification-Mode: true` where the operation declares it; it then reads objects without position access. Many other reading operations (change feed, totals, chats, calendars) show such a key the whole company even without the header, so leaving it out does not narrow the key.
3. A bot that answers each employee only with what they see: give it "API лише ActAs (читання очима посад)" and pass the positions of a verified sender in `X-Act-As-Position-Ids`, up to 50. The answer is what the people now acting in those positions see (the acting person if there is one, otherwise the staff employee, not a referent), for several positions all of it together.

## What it does not do
- "Super Admin API" read level does not change anything beyond what an ordinary key may.
- The header works only on reading operations that declare it (search by text through the document list, not the separate full-text search operations) and does not let the program change anything as those positions.
- **Does not work when:** even one position in the header does not exist, is inactive, vacant or a service one, or its employee is blocked, inactive or has no roles there: the whole request is refused and names every such position with the reason. Leave them out and repeat.
- Without the header the bot acts only from its own position.
- A key with both "API лише ActAs (читання очима посад)" and "Super Admin API" is refused every request without the header: give them to different assignments.
- In an encrypted company texts and files come encrypted.

## What happens by itself and to others
- **Opens access:** "Super Admin API" change level acts without position access, except signing and, for a registered document, changing the executor, where it has its own conditions.
- The program must take the positions from its own verified sender: Schrift does not check who asked the bot.
- Whoever gets the key gets all of this.

## Limits
A role cannot be narrowed for one key: all keys of one **assignment** have the same rights, apart from the marks "Тільки для читання" and "Для ШІ" and the owner's permission of irreversible actions for one AI key. Roles and access level belong to the assignment, so keys of the staff employee, the acting person and the referent of one position can differ: a referent's key sees the position's documents only up to the referent's own access level.

## Undo
Remove the right from the role or delete the key.

## Related
- `own-ai-assistant.md`
- `get-key.md`
