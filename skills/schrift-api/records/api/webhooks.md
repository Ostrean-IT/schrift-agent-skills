# Webhooks

**Asks like:** щоб наша система одразу знала про зміни, вебхук перестав приходити, налаштувати повідомлення про підписання, чтобы Шрифт сам слал события, як відновити вебхук запитом, чи передається вміст документа
**In short:** Schrift sends signed HTTPS calls on events the key's position takes part in. A receiver that keeps failing is switched off; do not count on being told, check the status.
**Not this:** asking for changes on a schedule -> `read-changes.md`.

## Where
- "Профіль співробітника" -> "Мої посади", position ticked in the positions menu -> "API ключі" -> "Веб-хуки" in the key row -> "Додати веб-хук".
- API: `ListWebhookEventTypes`, `CreateWebhookEndpoint`, `UpdateWebhookEndpoint`, `ListWebhookDeliveries`, `RedeliverWebhookDelivery`, `ResumeWebhookEndpoint`, `RotateWebhookEndpointSecret`, `TestWebhookEndpoint`; addresses of the requests and the signature check are in `../../references/api-work.md`.

## Who can
The key owner for their own key; needs the right to change "Об'єкти - Дії", even only to view the web-hooks, and a tariff with the external API.

## Before you start
A public https address on port 443 and a receiver that checks the signature.

## Already filled in
A new address starts activating and first gets a resync request.

## Steps
1. Add the address and choose events; keep the signing secret.
2. The receiver verifies each message over the raw body, skips repeats by `webhook-id` (keep them at least 7 days) and answers 2xx within 10 seconds.
3. Press test and look at the delivery log.

## What it does not do
- A call carries only the kind of event and the ids of the objects, no names, texts or files: read the object by the API with the same key.
- Events that happen during a manual pause are not sent later.
- Events that happen while it is switched off for failures are not sent later either: after "Відновити" the receiver rereads the data, as the resync request asks.
- It can send the same event twice.
- Does not send events the position is not involved in.

## What happens by itself and to others
- **Does not work when:** the receiver stays silent or answers 5xx, 408 or 429: the delivery is repeated for about 3 days, then the subscription is switched off; one last `endpoint.disabled` call is tried to the same address. Other refusals (4xx) get two more tries, then that call is marked failed and the subscription goes on; five events in a row refused with 401, 403, 404 or 410 switch it off. Fix the receiver and press "Відновити".
- **Cannot be undone:** if the key is found unusable before a delivery (employee blocked or gone, assignment ended, position without rights), the webhook is switched off for good and waiting events are dropped; unblocking does not resume it, so create a new one.
- After resume or activation the receiver is asked to resync; a very large change also arrives as a resync request.
- While "Використання зовнішніх API" is off, new events are dropped; queued ones wait, and each active address gets a resync request when it is back.
- **Cannot be undone:** deleting the key removes its webhooks and log.

## Limits
Up to 3 per key and 50 per company, switched-off ones counted. Delivered calls stay in the log 7 days, failed 30; redelivery within 7 days. The old secret stays valid 24 hours after rotation.

## Undo
Delete or pause the webhook. Only one switched off for a failing or refusing receiver can be resumed, with the option to discard what waits; one switched off for another reason (the company was closed, the key became unusable) is created anew.

## Related
- `get-key.md`
- `limits.md`
