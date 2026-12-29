# Appoint a substitute for your own position while you are away

**Asks like:** іду у відпустку, хто мене замінить, як делегувати повноваження, призначити заступника, передати права на час хвороби, замещение на время отпуска, немає кнопки делегувати
**In short:** The staff holder of a position gives another employee a temporary right to work on that position. The costliest miss: the window opens with every role ticked (signing too) and the widest access level, so the substitute sees personal chats and can sign and approve unless this is reduced.
**Not this:** passing documents to another position for good -> `hand-over-position-work.md`; an administrator does it instead of the person -> `appoint-substitute-as-administrator.md` (being away is no obstacle: you can delegate from anywhere).

## Where
Click the position name at the top -> "Профіль співробітника" -> tab "Мої посади" -> the position -> "Делегувати повноваження".
API: for delegation by the holder look for the operation in the OpenAPI file; `CreateAssignment` is the administrator's variant. One substitute for one position at a time, no bulk way in the web app.

## Who can
This way - only the person with "Штатне призначення" on the position (an administrator appoints an acting person for them in another place: `appoint-substitute-as-administrator.md`), with the right to change "Об'єкти - Дії"; administrator rights are not needed. An acting person or a referent has no button and cannot delegate further. A position with the role "Власник": only a staff owner, or anyone else only after all owners have not entered for 7 days; otherwise "Цю дію може виконати тільки співробітник, який має штатне призначення з роллю Власник". A position with the role "Адміністратор": the holder delegates only if "Адміністратор" or "Власник" is switched on for them personally, otherwise they are refused. Setting any vacation status is not needed: absence itself gives nobody any access.

## Before you start
- The position is ticked in the positions menu at the top. Otherwise instead of the button there is "Делегування та API-ключі доступні після вибору цієї посади в меню посад".
- The substitute is active, not blocked and at this moment is the one who executes some position: its staff holder while nobody is acting on it, or its acting person. Not in the list: people without a position, referents only, and staff holders whose every position has an acting person now.
- Your position may write to a position of that person. While the company has "Обмін інформацією без обмежень" on, this is always so; when it is off, only people allowed by the position's communication rules are listed. If nobody is allowed, the button is absent.
- Nobody else is acting on the position in an overlapping period: "На посаду … призначений виконуючий обов'язки …". Equal end and start times count as overlapping.
- On the free tariff the limit of users is checked.

## Already filled in
- "Початкова дата" - now.
- **Opens access:** "Кінцева дата" - empty: access without end until somebody ends it.
- "Рівень доступу" - your own level, the widest you can give.
- "Тип призначення" - "Виконує обов'язки"; if someone is acting now, only "Референт" is offered.
- "Делеговані ролі" - all your roles are ticked, signing included, and "Власник" or "Адміністратор" if you have them: left ticked, they give the substitute the rights of managing the company.

## Steps
1. Open "Делегувати повноваження" and choose the employee.
2. Choose "Виконує обов'язки" (takes your place, one at a time) or "Референт" (a helper, any number).
3. Set the start and end dates; a future start is allowed.
4. Lower "Рівень доступу" and untick the roles that are not to be given. While "Користувач, усі права" is ticked, the two narrower basic roles are ticked and locked, so untick it first. At least one role stays. A role you do not have cannot be given.
5. "Зберегти".

## What it does not do
- Cannot allow approving while forbidding signing: approval, visa, confirmation and signing are one and the same right. Of the user roles only "Користувач, усі права" gives it; with "Користувач, усі права крім підпису" the substitute can neither sign nor approve.
- Does not pass a level more secret than yours, roles you do not have, or your other positions.
- Does not take anything from you: you keep access and notifications, both work at once.
- Does not move documents or tasks: they stay on the position.
- Does not redirect calls, letters or tasks sent to your other positions: each position is delegated separately.
- Does not start automation rules with "Нове штатне призначення на посаду" and does not close personal chats.

## What happens by itself and to others
- The window closes at once; a refusal comes afterwards as a pop-up, and then nothing was saved.
- **Opens access:** the substitute gets the documents, tasks, chats (personal ones too) and incoming events of the position within the chosen level, after ticking the position in the positions menu.
- **Sends a message:** the employee gets a letter about a minute later. With a future start the assignment is visible at once but works only from its date.
- It ends by itself on the end date. One day before and at the end the substitute gets a letter and a feed notification.
- What the substitute sees and may do -> `work-as-substitute.md`.

## Limits
One staff holder and one acting person per position in the same period; referents are not limited. One employee cannot have two overlapping assignments on the same position. The level cannot be higher than yours: "Рівень доступу заданий невірно".

## Undo
Can be ended or changed at any time -> `change-or-end-substitution.md`. What the substitute did in the meantime stays.

## Related
- usually next: `work-as-substitute.md` - what the substitute has to do to begin
- usually next: `change-or-end-substitution.md` - return earlier or later
- instead, when the absent person did not do it: `appoint-substitute-as-administrator.md`
- whole situation: `employee-goes-on-vacation.md`
