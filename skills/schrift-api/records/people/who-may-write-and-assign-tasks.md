# Limit or open who may write to whom and give tasks to whom

**Asks like:** як заборонити співробітникам ставити задачі директору, не можу відправити повідомлення цій людині, почему нельзя поставить задачу, щоб кожен писав тільки своєму відділу, "З вказаною посадою не дозволена…"
**In short:** Two company switches open messaging and task assignment to everybody. When a switch is off, only the rules set on each position work, and a position without a rule is refused.
**Not this:** who may see a document - it is access, not these rules; who may talk to counterparties - the role "Зовнішні комунікації" -> `give-role-to-position.md`.

## Where
- "Адміністрування" -> "Акаунт компанії" -> "Загальні налаштування": "Обмін інформацією без обмежень" and "Вільна постановка задач".
- Rules of one position: "Адміністрування" -> "Довідники" -> "Організаційна структура" -> the position -> tab "Комунікації" ("Комунікації посади"): "Інформацію" "надсилати" / "отримувати", "Задачі" "доручати" / "виконувати".
- API: `ListCustomerSettings` and `UpdateCustomerSettings` for the switches; `ListPositionSendRules` and `UpdatePositionSendRules` for a position (send all four flags of a listed position: an omitted flag is removed; positions not listed stay as they are). `VerifyEventSendRules` checks recipients.

## Who can
- The company switches: the right "Загальні налаштування" (change), by default only "Власник"; "Адміністратор" can only read them.
- Position rules: the right "Організаційна структура та Співробітники" (change): by default "Власник", "Адміністратор" and "Адміністратор підрозділу" - the last one, on the screen and through the API, only when both positions of the rule are in the departments they administer.

## Before you start
While a switch is on, the matching rules of positions do not limit anybody, and while "Вільна постановка задач" is on the tab "Комунікації" has no button "Редагувати": the rules cannot be prepared on the screen beforehand. So one person (a director) cannot be protected alone: the switch goes off for the whole company, and every position that must still write or give tasks needs its rule. Unticking "Обмін інформацією без обмежень" also unticks "Вільна постановка задач"; ticking free tasks ticks free exchange.

## Already filled in
Both switches are on by default: everybody may write to everybody and give everybody tasks. A new position gets the information rules in both directions with the other positions of its department, and no task rules: after the switches go off, people write inside their department and give tasks only to themselves until you set the rules.

## Steps
1. Untick the switch in "Загальні налаштування".
2. Open every position that needs it and set the rules in "Комунікації". The rules are in the state they were in before; they are set for each position individually.
3. Check with a person of that position that the needed recipient can be chosen.

## What it does not do
- A rule works in one direction: "A may write to B" does not let B write to A.
- Only direct rules count: there is no passing through a third position.
- **Another way:** the superadmin mode and Schrift support are not bound by the rules. A position never needs a rule to itself.

## What happens by itself and to others
- Sending without a rule is refused ("З вказаною посадою не дозволена …").
- **Does not work when:** a message goes to a working group with members the sender may not write to: they are silently left out, there is no refusal.

## Limits
Switching off takes back nothing: messages and tasks already sent and access already given stay. The rules are checked when something new is sent, a scheduled message at the moment of sending. In an existing conversation a reply to the participants of that message still goes; a new message to a position without a rule is refused. For counterparties a separate company setting "Автоматично призначати роль «Зовнішні комунікації» новим посадам" exists.

## Undo
Tick the switches again, both of them: ticking only "Обмін інформацією без обмежень" does not return "Вільна постановка задач" (ticking free tasks returns both). Or add the rule back on the position.

## Related
- usually next: `create-position.md` - a new position needs its task rules
- instead, when a section or button is missing: `missing-section-or-button.md`
