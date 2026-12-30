# Call a colleague or a guest

**Asks like:** як подзвонити колезі, позвонить клиенту по документу, чому немає кнопки дзвінка, дзвінок не проходить, додати людину в дзвінок, "Неможливо приєднатися до дзвінка"
**In short:** An audio or video call from a chat, a person's card or a document. The most costly slip: calling a guest of a document who does not have the page open; it only becomes a missed call.
**Not this:** a meeting people join themselves by code or link -> `meeting-room.md`; messages -> `write-message.md`.

## Where
- "Подзвонити" in a chat, a person's card, or a document or task header.
- Call history: the section "Дзвінки" of the phone and desktop apps; the web has no such section, a call shows there in the events of its chat, document or task.
- API: look for the operation in the OpenAPI file.

## Who can
Positions of the company; outside contacts only if your position may communicate outside the company. A contact without their own linked Schrift account has no call button.
**Another way:** invite such a contact to a meeting (`meeting-room.md`), or call them as a document guest.
**Does not work when:** you are only a referent on the position, an acting person holds your position now, or the other person has no Schrift open and no app signed in ("Цей користувач зараз недоступний для дзвінка").

## Before you start
For a document guest, agree on the time: it rings only while the guest has the document page open.

## Already filled in
In the web the position you call from is chosen for you; with several a window "Дзвонити від імені" asks. A call from a document is prefilled with people who have access.

## Steps
1. Press "Подзвонити".
2. Check the list of people.
3. Choose audio or video and call; "Приєднатися" joins a call already going.
4. "Додати учасника" adds people to a running call: in an ordinary call only employees of your own company.
5. "Поділитися екраном" shows your screen in a running call; according to the help center, macOS asks for the screen-recording permission and an app restart the first time.
6. To check that all participants share the same encryption keys, press the badge "Зашифровано" and compare all 20 digits of "Код безпеки" by voice; if one differs, say nothing confidential and end the call. The code changes when somebody joins or leaves.

## What it does not do
- A counterparty cannot be added to a running call; call them from the start or hold a meeting.
- A document guest gets no push and no letter about an incoming call.

## What happens by itself and to others
- **Opens access:** when you start a call from a document and pick someone outside its working group, the person is added to the group and stays there after the call (needs the right to open access). "Додати учасника" during a running call opens no access.
- **Sends a message:** recipients ring; with no answer for 75 seconds the call is missed and shows in the feed. A guest with no open page misses it at once.
- **Sends a message:** a missed call written for a document guest reaches them, like any new record, by the ordinary e-mail about new information with a link.
- Calls between employees are end-to-end encrypted when started from an up-to-date app; calls with a document guest and meetings can use a key kept on the server, the badge shows which.
- The badge in the call window shows the actual mode: "Зашифровано" is end-to-end, "Шифрування з ключем сервера" uses a key kept on the server. "Є учасники не з дзвінка" means an unlisted device is in the protected group: say nothing confidential until you know whose it is. A call that cannot be protected ends with "Не вдалося захистити дзвінок".

## Limits
- Up to 500 participants.
- An encrypted call in a browser needs a current Chrome, Edge, Firefox or Safari; an old app has to be updated, or join from a browser.
- "Неможливо приєднатися до дзвінка" gives no reason; usually the call is already over or you are in another one. End the other call, then call back.
- While your company is blocked for non-payment, calls cannot be started or joined (`../company/renewal-and-debt.md`).
- **Not on production yet:** this ban. Today calls work in such a company.

## Undo
Hang up; a call cannot be taken back once it rang.

## Related
- `meeting-room.md`
- `push-and-live-signals.md`
