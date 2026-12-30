# Inform, give work or ask for a decision inside the route

**Asks like:** щоб бухгалтерія просто побачила, додати виконавця в маршрут, отправить для ознакомления вместе с подписями, чому вони нічого не отримали, підписи зупинились після виконання, "Комунікація не дозволена", документ не реєструється через «До виконання»
**In short:** "До відома", "До виконання" and "До розгляду" rows can stand in "Процес підписання" among the signatures. With "Автонаправлення" or the company's stage control, a "До виконання" or "До розгляду" row there holds the next signatures until its task is closed, and with a stage it holds registration too. Any outcome closes it, cancelling the task as well; no signature is needed.
**Not this:** recipients after registration -> `../documents/send-after-registration.md`; a task not tied to the route -> `../tasks/task-for-document.md`.

## Where
Web app: "Процес підписання" (works before registration) or the block "Розсилка та резолюції" (goes out at registration); the document menu "Надіслати документ" sends at once. API: CreateDocumentPlanItem.

## Who can
Whoever can edit the route -> `send-for-signing.md`.

## Before you start
Decide when they must get it: during signing - a row in "Процес підписання"; after registration - "Розсилка та резолюції"; right now - "Надіслати документ".

## Already filled in
none

## Steps
1. Choose the kind: "До відома" (must see, no task), "До виконання" (must do), "До розгляду" (must decide).
2. Put it in the needed stage -> `order-and-stages.md`.

## What it does not do
- A row in "Розсилка та резолюції" gives the recipient nothing before registration: they see no document, unless they already have access another way.
- "До відома" creates no task, asks for no confirmation and does not remind. Whether it was opened is seen in the event details: the date and time of reading of those notified -> `../communications/was-it-read.md`. That shows the notice was opened, not that the person agreed; no mark does not prove they did not see it. For proof of acquaintance ask for a signature -> `group-signing.md`.
- "До відома" does not hold later stages; "До виконання" and "До розгляду" in "Процес підписання" do, though not for a row you send by hand without stage control. A row without a stage does not hold registration, nor does one in "Розсилка та резолюції" -> `resolutions.md`.

## What happens by itself and to others
- With "Автонаправлення" on, the rows in the route go out at their turn.
- The recipient gets access to the document; after it is sent the mailing row reads "Надійшов", which does not mean read.

## Limits
The same recipient stands as "До відома" only once in both blocks together (when added by hand); "До виконання" and "До розгляду" may repeat, also beside a signature row. A repeat is refused with "Комунікація не дозволена" and the names: remove those people from the new row, the existing one is enough.
Registration sends the waiting recipient rows, and if one cannot be sent the registration is undone. A row to a switched-off position fails this way ("Помилка запуску розсилки"): replace or delete it before registering. Inside a department or group such positions are simply skipped.

## Undo
Before sending, delete the row. After sending, the person keeps the access already received; close it separately -> `../documents/close-access.md`.

## Related
- recipients by rule or template: `../automation/template-route.md`
- resolutions of a manager: `resolutions.md`
