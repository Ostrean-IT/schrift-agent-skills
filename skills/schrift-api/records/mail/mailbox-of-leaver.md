# The mailbox of a person who left

**Asks like:** співробітник звільнився, а його пошта працює, людину перевели на іншу посаду і пошта лишилась, вимкнути пошту колишнього, отключить почту уволенного, хто тепер читає його листи
**In short:** Ending an assignment does not switch mail off. The mailboxes stay on the position, keep loading letters and can send, so whoever holds or acts for the position next can read the new letters and write from that address. The same after a move to another position: the mailbox does not follow the person; connect it on the new position and switch off the old one.
**Not this:** ending the assignment itself -> `../people/end-assignment.md`; connecting -> `own-mailbox.md`.

## Where
- "Організаційна структура" -> the position card -> tab "Інтеграція email" (own mailboxes and, under "Шрифт email", the Schrift addresses of each holder).
- The person's own way while still employed: "Профіль співробітника" -> "Email інтеграції".
- API: look for the operation in the OpenAPI file.

## Who can
Changing or switching off a mailbox in the card needs the change right "Організаційна структура та Співробітники".

## Before you start
Decide whether the address should keep receiving: partners may still write to it. A letter to a deactivated Schrift address is not kept anywhere; letters to a switched-off own mailbox stay at the mail provider and load after "Активувати".

## Already filled in
none

## Steps
1. Open the position card, tab "Інтеграція email".
2. For each own mailbox press "Деактивувати" (keeps the settings) or "Видалити".
3. Under "Шрифт email" deactivate the former holder's Schrift address.
4. Change the password at the mail provider too, if the person knew it or has the mailbox in a phone: nothing in Schrift closes it there.
5. If the mailbox stays in use, enter the new password in its connection in the same tab at once (connected through Google: connect it again), otherwise new letters stop arriving in Schrift.

## What it does not do
- Does not happen by itself when the person leaves, is blocked or removed.
- Does not remove letters already received: they stay in Schrift.

## What happens by itself and to others
- Until switched off, the former holder's Schrift address keeps receiving letters into the position.
- A deactivated Schrift address answers senders that the mailbox is inactive, and its holder, if still on the position, can switch it on again in the profile.
- A mailbox left on an archived position no longer opens letters to that position: its address is treated as an ordinary one.

## Limits
none

## Undo
"Активувати" switches a mailbox back on.
**Cannot be undone:** "Видалити" removes the connection; letters waiting to be sent from it are never sent.

## Related
- `../people/employee-leaves.md` - the whole dismissal
- `company-mailboxes.md`
