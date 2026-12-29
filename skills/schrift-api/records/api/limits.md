# API limits

**Asks like:** чи заблокують нашу інтеграцію, помилка 429, скільки запитів можна, увеличить лимит API, интеграция перестала отвечать, який ліміт на нашому тарифі
**In short:** The number of requests per minute and per day is limited by the tariff, for all programs of the company together and apart from the web app. Over the limit the answer is 429: wait the seconds given.
**Not this:** 401, 403, 422 -> `get-key.md`.

## Where
- Every answer of the external API carries the headers `RateLimit` and `RateLimit-Policy`.
- API: a 429 answer names the limit and has `retryAfterSeconds`, `Retry-After` and `X-RateLimit-*`.

## Who can
none

## Before you start
Ask how the program learns of changes: does it poll documents, plans and cards in a loop or subscribe to events, and does it filter the list by type, template and party?

## Already filled in
The limit follows the tariff and the number of employees in the latest invoice, and changes with the next one; a company can have its own value.

## Steps
1. On 429 wait `Retry-After` and repeat.
2. Replace polling with webhooks (`webhooks.md`) or the change feed (`read-changes.md`), and filter lists.
3. Then, if still not enough, ask support about a higher limit.

## What it does not do
A higher limit does not remove the cause when a program polls without filtering.

## What happens by itself and to others
- **Does not work when:** another program of the company has used the limit up: it is common, so all of them are refused until the window ends.
- The window has a fixed end: repeats do not make the wait longer, but they are all refused. A rejected request also counts in the window that rejected it; one refused by the minute limit does not use the day limit.
- The day window starts at 00:00 UTC.
- A refusal by the traffic limit on file requests can come after the action has already happened: check before repeating a change.

## Limits
- Requests a minute / a day for up to 100 employees: Free 100 / 100 000, Pro 300 / 300 000, Premium and Enterprise 500 / 500 000; an individual plan can differ.
- Both numbers grow by 0.1 for every further hundred started: 101-200 employees x1.1, 201-300 x1.2, 901-1000 x1.9. Pro with 250 employees has 360 a minute and 360 000 a day; with 954, 570 and 570 000.
- Keys marked "Для ШІ" together use at most 30 % of the company's minute and day limits, and each request also counts in the common limit, so they can be stopped while the company still has room.
- A separate traffic limit applies to file requests.

## Undo
none

## Related
- `read-changes.md`
- `webhooks.md`
