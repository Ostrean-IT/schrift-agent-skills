# An accounting system or CRM creates documents in Schrift

**Asks like:** щоб 1С створювала документи в Шрифті, CRM отправляет договоры на подпись, інтеграція створює документи без маршруту, как узнавать, что документ подписан, не опитуючи все
**In short:** create the document with automatic route start off, fill it fully, then set the executor with the start on; follow changes by filters and events, not by reading everything.
**Not this:** the API calls -> `../api/create-objects.md`; reading changes -> `../api/read-changes.md`; who the key acts as -> `../api/key-rights-and-visibility.md`.

## When it fits
Documents are born in another system and should be signed or approved in Schrift.

## What is there already
- Creating documents and the cases where the route does not start -> `../api/create-objects.md`.
- Events and webhooks -> `../api/read-changes.md`, `../api/webhooks.md`.
- Adding rows after the start and protection from doubles -> `../api/create-objects.md`.

## Ways companies took
Seen in one company: create with the start off, then change the executor with the start on; filters by kind, template and party plus events instead of reading all documents.

## Ask first
- Which documents the system creates, from which template, and who is the executor in Schrift.
- What the system needs back: status, signed file, number.

## Order
1. One test document by hand through the API; read its plan and feed.
2. Create with the start off; add files, fields, parties.
3. Set the executor with the start on.
4. Subscribe to events or filter by kind, template and party for the way back.

## Went wrong
- When a signing row next in turn was added after the launch, the route stopped, often without an error in the answer -> `../api/create-objects.md`.
- When a request whose answer was lost was repeated without the `Idempotency-Key` header, a second document appeared -> `../api/create-objects.md`.
- When the template was expected to add its route and files by itself, documents came without them -> `../api/create-objects.md`.

## How to see it works
Every test document reaches its first signer; the system receives the status change without reading all documents.

## Records
- `../api/create-objects.md`
- `../api/read-changes.md`
- `../api/webhooks.md`
- `../api/key-rights-and-visibility.md`
