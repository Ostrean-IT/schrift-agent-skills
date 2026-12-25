# Notifications, messages and communication

Goals behind short questions about where incoming information arrives, who gets notified and how, messages and chats, calls and meetings, company e-mail and support. Address base for every Source: https://help-ua.ostrean.com/shcua/ (add `.md` for plain Markdown). Before you promise a detail - a tariff, a default, a menu path - read the article.

For deadline reminders, overdue tasks and "A nudge to the signer" see the control section (`control.md`).

## Incoming in one place: the "Комунікації" section

### "Where do I see everything that came to me?"
**Goal behind it:** one place for all incoming correspondence and notifications, nothing lost.
- **"Комунікації" (communications) section** - first item of the main menu (also opens by clicking the logo); correspondence on documents, tasks, folders, valuables, chats; links from e-mails, notifications and bookmarks open here; a counter of new events by the section name.
  - How to switch it on: always on.
  - Source: --, -31
- **"Вхідні" (inbox)** - objects with incoming correspondence ordered by the last incoming event; your own replies do not raise a row; objects with only your own messages are not shown.
  - How to switch it on: work style "Як пошта" opens it; item "Вхідні".
  - Source: --
- **"Усі" (all)** - every object you correspond about, also those cleared from the inbox; filter "Напрямок" (Вихідні/Вхідні); view "За перепискою" or "За доступом" (default; any accessible event raises the object); the choice is kept on all devices.
  - How to switch it on: item "Усі", switch icons above the feed.
  - Source: --, -7
  - Correction (22.12.2026): the help statement view "За перепискою" (default) (--) is outdated; the default is the access view (the two views are «Переписка» and «Усі події»).
- **Every path (by hand, template, rule, API, import):** [Sort out incoming actions ("Розібрати") and read correspondence](../functions/documents.md#sort-out-incoming-actions-розібрати-and-read-correspondence); [Unread, pin and triage in "Комунікації"; chats](../functions/people.md#unread-pin-and-triage-in-комунікації-chats)

### "Can it work like my messenger / like my e-mail?"
**Goal behind it:** process incoming in a familiar way.
- **Work style** - "Як месенджер" (as a messenger: Усі, Відкладені, Видалено; the default), "Як пошта" (as e-mail: Вхідні, Відкладені, Усі, Видалено), "Розбираю події" (I process events: Розібрати, Усі, Видалено); personal, works on all devices; on the first visit a hint "Як ви працюєте з подіями?" offers the choice.
  - How to switch it on: employee profile -> tab "Налаштування оформлення" -> "Як я працюю з подіями"; every employee for themselves.
  - Source: --, -7
- **"Розібрати" (to process) as a to-do queue** - new events sent with a notification wait here until read (a click on the row reads it); "Приховати зі списку Розібрати" / "Додати до списку Розібрати" for one event, "Прибрати все" for all; removed events are not deleted.
  - How to switch it on: work style "Розбираю події".
  - Source: --

### "How do I get through a pile of unread quickly?"
**Goal behind it:** clear the inbox fast without losing what matters.
- **Read and clear** - "Прочитати" on a row, "Показати"/"Згорнути" for several unread, "Прочитати все" (Вхідні and Усі, after confirmation), "Прибрати прочитані" (Вхідні only; it removes every read row of the current filter, pinned ones too), "Прибрати з вхідних" (the object is marked read and comes back on a new unread incoming event).
  - How to switch it on: buttons on the row and above the feed.
  - Source: --
- **"Відкладені" (postponed)** - "Відкласти" (flag) on an event in the feed or in the "Події" tab; "Готово" removes it from the list; in every work style.
  - How to switch it on: flag icon on the event.
  - Source: --
- **"Непрочитані" and "Обрані" (favourites)** - show only objects with unread events, or starred ones (filter "Обрані" in Вхідні and Усі).
  - How to switch it on: icons above the feed, star on the row.
  - Source: --, -1271059221
- **Every path (by hand, template, rule, API, import):** [Sort out incoming actions ("Розібрати") and read correspondence](../functions/documents.md#sort-out-incoming-actions-розібрати-and-read-correspondence)

### "Keep the most important things on top"
**Goal behind it:** key documents and chats always at hand.
- **"Закріпити" (pin)** - up to 20 objects above the feed in "Усі", drag to reorder (same order in all browsers), "Відкріпити"; the chat "Нотатки для себе" can be pinned and stays first.
  - How to switch it on: hover over the row -> "Закріпити".
  - Source: --

### "Find what I discussed with a certain person / an old message"
**Goal behind it:** find correspondence by person, type, period or words.
- **Filter by contact** - block "Комунікації" in the left panel (contacts and employees with history, search, "в мережі" (online) mark); a click leaves only objects with that person and the last event with them.
  - How to switch it on: click the contact in the left panel.
  - Source: --, -31
- **Filters and search** - object kind (documents, tasks, chats, folders, valuables, e-mails, calendar), search panel with "Комунікації", "Теги", "Доступ", "Типи подій", "Період", "Відкладені", "Спільні", "Напрямок"; plus full-text search.
  - How to switch it on: filters above the feed in Вхідні and Усі; object type "Чати" finds chats.
  - Source: --, -50, -1271059221, copy-of
- **Every path (by hand, template, rule, API, import):** [Search everything you may see (global search)](../functions/documents.md#search-everything-you-may-see-global-search)

## Who gets notified, and how

### "Too many or too few notifications"
**Goal behind it:** the right signal reaches the right person.
- **E-mail notifications** - per user per company: new events (every 1 or 4 hours, only if the event is still unread on the web and in the mobile app) and "Контрольні задачі на сьогодні" (control tasks for today, daily at the chosen time), or off.
  - How to switch it on: employee profile -> tab "Email сповіщення" (the help says "Налаштування сповіщень на пошту"); every employee for themselves.
  - Source: -12, --, -4
- **Silent vs notified sending** - the sender chooses per recipient: bell on = new event (counter, "Розібрати", e-mail if unread, mobile push), bell off = access in "тихий" (silent) mode; works for messages and for opening access.
  - How to switch it on: the bell next to each recipient when writing or opening access.
  - Source: -31, -7, -25, --
- **"Відстеження подій" (event tracking)** - all events of an object, also silent ones and those you see as a working-group member, arrive with a notification; the same place shows who tracks.
  - How to switch it on: bell icon at the top of the object's right part; each recipient for themselves.
  - Source: --, -31, -3, -2
- **Work style and triage** - "Розібрати", "Відкладені", "Прочитати все" and "Прибрати прочитані" (see "Can it work like my messenger / like my e-mail?").
  - How to switch it on: "Комунікації".
  - Source: --
- **Mobile push** - comes to the phone of everyone who has the Schrift app and has not switched it off.
  - How to switch it on: on the phone - the operating system's notification settings for the Schrift app; on the web - the browser's site settings (product owner, 17.12.2026).
  - Source: -30
- **Hide routine noise in the event feed** - "Фільтр за типами подій" (saved and applied to all documents and tasks, "Скинути" resets); "Показувати другорядні події" (secondary events, off by default).
  - How to switch it on: tab "Події" -> "Фільтр за типами подій"; personal.
  - Source: -7
- **Language of letters and pushes** - e-mails and pushes go in the recipient's own interface language, not the sender's; a language without translations falls back to the same language of another country, Ukrainian for "uk", otherwise English.
  - How to switch it on: automatic.
  - Not described in the help (22.12.2026).
- **Every path (by hand, template, rule, API, import):** [Favourites and watching](../functions/documents.md#favourites-and-watching); [Get notified: e-mail for new events and today's tasks](../functions/people.md#get-notified-e-mail-for-new-events-and-todays-tasks); [Mobile push and the badge](../functions/people.md#mobile-push-and-the-badge)

### "I rarely log in - how do I not miss things?"
**Goal behind it:** stay informed outside the system.
- **E-mail digest** - see "Too many or too few notifications"; the mail is not sent for what you already read in Schrift.
  - Source: -12, --
- **Mobile app push and badge** - instant push for new events (unless switched off); the badge on the app icon shows the number of unread events. Opening the mobile app on "Розібрати" marks all unread events of that company read and resets the badge.
  - How to switch it on: install the SCHRIFT app (App Store / Google Play).
  - Source: -30, -24
- **Daily e-mail about today's tasks** - number of control tasks due by the end of today at the chosen time, overdue ones included (it repeats every day while a task is overdue); only to someone active in the company within the last day.
  - How to switch it on: employee profile, e-mail notifications, "Контрольні задачі на сьогодні".
  - Source: -4, -12
- **Every path (by hand, template, rule, API, import):** [Get notified: e-mail for new events and today's tasks](../functions/people.md#get-notified-e-mail-for-new-events-and-todays-tasks)

### "Notice new events while I work elsewhere"
**Goal behind it:** do not miss something urgent.
- **In-app signals** - counter by the section name, pop-up top right, red dot on the browser tab icon.
  - How to switch it on: always on.
  - Source: --
- **Other positions** - the bell on the position selection panel swings every 5 minutes while another of your positions has unread events.
  - How to switch it on: always on.
  - Source: --
- **Reactions and system notifications panel** - smiley button left of the main-menu sections: emoji reactions to your events and system notifications (Score award, Вчасно exchange problems, access blocked/unblocked, accepted invitation, deactivated automation rule); kept 30 days; an animated bell marks new ones.
  - How to switch it on: the smiley button in the main menu.
  - Source: -5
- **Every path (by hand, template, rule, API, import):** [Live signals in the app and who is online](../functions/people.md#live-signals-in-the-app-and-who-is-online)

### "Make sure a colleague notices, or share quietly"
**Goal behind it:** attention only where it is needed.
- **Silent or notified access** - "тихий доступ" (silent) or "зі сповіщенням" (with notification): the latter gives an event in "Розібрати", e-mail and mobile push (unless switched off by the user).
  - How to switch it on: choose when opening access.
  - Source: -25, -31
- **Participant roles** - "Без сповіщення" (access, no notification), "Спостерігачі" (observers: see progress, execute nothing), "Прихована копія" (hidden e-mail addressee), "Одержувач" (receiver, gets a notification).
  - How to switch it on: role when adding a participant.
  - Source: api-glossary
- **Warning before mass notification** - when 5 or more participants will be notified, a warning appears; "Зрозуміло" hides it in this browser (not when the recipient field is hidden).
  - How to switch it on: always on.
  - Source: -31
- **Every path (by hand, template, rule, API, import):** [Choose who is notified when you write or share](../functions/people.md#choose-who-is-notified-when-you-write-or-share)

### "Everyone on a document sees a message, including people added later"
**Goal behind it:** shared context without disturbing newcomers.
- **"Робоча група" (working group) as recipient** - with the bell, current members are notified; members who join later get access without a notification.
  - How to switch it on: the recipient field when writing a message.
  - Source: -2, -7
- **Company default** - "Пропонувати доступ робочій групі до нової події" (offer the working group access to a new event; the help still uses the older name "Пропонувати доступ до подій всій робочій групі") adds the working group to "Одержувачі" by default; it can be removed per message.
  - How to switch it on: "Акаунт компанії" -> general settings; who can open company settings: the owner, an administrator or a custom role with that right.
  - Source: -2, -15, -31
- **Every path (by hand, template, rule, API, import):** [Choose who is notified when you write or share](../functions/people.md#choose-who-is-notified-when-you-write-or-share)

### "Will an outside person or an admin be told?"
**Goal behind it:** people outside the daily flow still learn about events.
- **Guest e-mails** - an external contact in the guest interface gets an e-mail about each new event addressed to them.
  - How to switch it on: always on.
  - Source: -13
- **Вчасно exchange stopped** - after two refusals in a row by API key, auto-sync is switched off and all company administrators are notified with Вчасно's reason; settings changes are in "Історія змін".
  - How to switch it on: always on; after fixing the cause, re-enable auto-sync in the integration settings.
  - Source: 1012483370
- **Schrift's own e-mails not arriving** (for example, a password reset) - a banner reports a delivery problem; after fixing the mailbox, "Скинути стан" (reset state) resumes sending. Applies only to transactional e-mails.
  - How to switch it on: the button in the banner.
  - Source: -11

## Messages on documents, tasks and folders

### "Discuss a document right in it, not in a messenger"
**Goal behind it:** the discussion stays with the document.
- **Correspondence on any object** - documents, tasks, folders, valuables; full history in the tab "Події" (events).
  - How to switch it on: quick-message panel at the bottom of "Події", or action "Надіслати повідомлення".
  - Source: -31, -7
- **One list of recipients** - employees, external contacts, counterparties, recipient groups, departments, whole organizations; type-ahead search.
  - How to switch it on: field "Одержувачі" when writing, sending a document or opening access.
  - Source: -7, -24
- **Every path (by hand, template, rule, API, import):** [Send a message or a note inside a document](../functions/signing.md#send-a-message-or-a-note-inside-a-document)

### "Write to only some people, or leave a note for myself"
**Goal behind it:** control who sees each message.
- **Split access in one discussion** - "Пишу одразу всім" (to everyone) or "Хочу вибрати одержувачів" (choose recipients); an empty recipient field makes a note only you see; restricted events carry a special icon.
  - How to switch it on: the recipient icon in the message panel.
  - Source: -31, -7

### "Reply, quote, react, forward"
**Goal behind it:** fast replies with the right people addressed.
- **"Відповісти", "Цитувати", "Цитувати обране"** - recipients are filled from the original event; emoji reaction from the hover actions.
  - How to switch it on: actions on an event.
  - Source: -31, -7
- **"Переслати" (forward)** - the event appears in another document, task or chat as a quote card with a jump to the original.
  - How to switch it on: action on an event.
  - Source: -31
- **Every path (by hand, template, rule, API, import):** [Send a message or a note inside a document](../functions/signing.md#send-a-message-or-a-note-inside-a-document)

### "Send files, screenshots, a long formatted text"
**Goal behind it:** everything needed in one message.
- **Files and formatting** - paperclip -> "Додати" (files-only message allowed); formatting, images from the clipboard, video links and embedding, emoji, voice-to-text; "Збільшене вікно" (enlarged window).
  - How to switch it on: icons in the compose window.
  - Source: -31, -24, -5
- **"@" mentions and links** - mention a colleague with "@"; paste a URL over selected text to make a link (not in the Word editor).
  - How to switch it on: text editor toolbar.
  - Source: -5
- **Saved phrases** - "Зберегти формулювання" / "Додати формулювання".
  - How to switch it on: text editor toolbar; each user for themselves.
  - Source: -5
- **Send keys** - Ctrl/Cmd+Enter sends (default); optional Enter = send, Shift+Enter = new line (per browser).
  - How to switch it on: gear icon on the quick-message panel.
  - Source: -31
- **Drafts** - unsent text kept in the browser for 30 days per object (files and recipients are not kept).
  - How to switch it on: always on.
  - Source: -31

### "Did they read it?"
**Goal behind it:** proof that the message reached the person.
- **"Деталі події" (event details)** - block "Надіслано зі сповіщенням", column "Коли прочитано і ким" (when read and by whom); marks "Очікується прочитання" and "Доступ був закритий до прочитання події"; also for counterparty employees and in chats.
  - How to switch it on: icon "ⓘ" on the event.
  - Source: -31, -7, --, -50, intercompany
- **"До відома" (for information) in a document's distribution** - the recipient gets access and a notification, no task; reading date and time are recorded in event details.
  - How to switch it on: line type "До відома" in "Розсилка та резолюції" (distribution and resolutions) of the document.
  - Source: -28, -40
- **Every path (by hand, template, rule, API, import):** [See who got an action and whether they read it](../functions/signing.md#see-who-got-an-action-and-whether-they-read-it)

### "Fix or take back a message I sent"
**Goal behind it:** correct a mistake.
- **Edit, delete, close access** - in event details or "Змінити подію"; delete in the feed, "Події" or details. Deleting a creation event deletes the object (for example the task), a file event deletes the file, an access event closes access to those without other grounds; dependent events go from latest to earliest.
  - How to switch it on: icon "ⓘ" or the event menu; the author freely if the event is only theirs, otherwise within the company term for changing data (1 day by default; owner, administrator or a custom role with that right are not limited).
  - Source: -7, -15
- **What deleting does not undo** - the author can delete a "До відома" sending or a message, and the access it gave closes; but what a person has already read stays read, and a notification or e-mail already delivered is not taken back.
  - Checked against the product (24.12.2026).
- **Every path (by hand, template, rule, API, import):** [Send a message or a note inside a document](../functions/signing.md#send-a-message-or-a-note-inside-a-document)

### "Reuse a standard list of recipients"
**Goal behind it:** no retyping of the same people.
- **"Група одержувачів" (recipient group)** - a directory: public or private, search, filters, archive; used in messages, document mailing templates and group signing.
  - How to switch it on: directory "Група одержувачів" -> "+ Створити", or in the recipients field tab "Групи одержувачів" -> "+ Нова група одержувачів".
  - Source: -31

## Chats and company news

### "Start a chat with colleagues or a counterparty"
**Goal behind it:** talk about a topic without a document.
- **Chat with topic and participants** - employees, counterparty contacts, recipient groups, departments or organizations; an empty topic makes the participants' names the title; renamable anytime. A chat without a topic is one per set of participants: a new message, file or call event for the same set lands in that existing chat (product owner, 17.12.2026). The help's line "Шрифт на відміну від месенджерів не допускає чати без теми" (-31) is outdated.
  - How to switch it on: main menu "Створити" -> "Чат"; on mobile "Чати" -> "Створити чат".
  - Source: -50, -31, -30, product owner, 17.12.2026
- **Personal chat (1-on-1)** - one per pair; a new message to the same people goes into the existing general chat.
  - How to switch it on: choose the person in "Комунікації" (left panel) - "Чат ще не розпочався" -> write.
  - Source: -50
- **Group chat** - two or more participants, change the members; avatar (PNG/JPEG, removable) by any participant.
  - How to switch it on: chat header -> "Змінити аватарку чату"; members via the access form or recipients.
  - Source: -50
- **Every path (by hand, template, rule, API, import):** [Chats and messages inside objects](../functions/documents.md#chats-and-messages-inside-objects); [Unread, pin and triage in "Комунікації"; chats](../functions/people.md#unread-pin-and-triage-in-комунікації-chats)

### "Keep private notes and files"
**Goal behind it:** a personal notepad inside Schrift.
- **"Нотатки для себе" (notes for myself)** - a chat with yourself, one per position, nobody can be added; can be pinned.
  - How to switch it on: "Комунікації" -> filter "Чати".
  - Source: -50, --

### "Delete or restore a chat"
**Goal behind it:** tidy up without losing shared work.
- **Delete / restore** - the chat owner can delete it when there are no incoming messages and own messages are within the term for changing data; "Видалено" (deleted) item; "Відновити" or "Видалити назавжди" in the chat menu (...); the Owner role has special rights.
  - How to switch it on: chat card menu (...).
  - Source: -50

### "Company news and announcements"
**Goal behind it:** staff read official news in one place.
- **Messages as publications** - rich text, links, screenshots, images, YouTube video; editable anytime.
  - How to switch it on: write in a chat.
  - Source: -1271059221
- **Targeted audience** - thematic chats per department, team or selected staff; confidential between departments; the help describes one chat "Корпоративні новини" (corporate news) as the known place to read news.
  - How to switch it on: create a chat with the chosen participants.
  - Source: -1271059221
- **Keep and find news** - star "Обране" and its filter; filters by participants, dates, tags, object type plus full-text search.
  - Source: -1271059221

## Calls and meetings

### "Call a colleague or a counterparty"
**Goal behind it:** talk by voice or video without another app.
- **Audio/video call** - from the chat header (chat members get it) or from an employee or external contact card ("Подзвонити" on the web); mobile, desktop and web app; "Приєднатися" joins an ongoing call; the call can continue on another of your devices; end-to-end encryption (MLS).
  - How to switch it on: the call button; on the web "Дзвонити від імені" picks the position. The position is picked from your assignments by itself; with several, a selection window opens - there is no position setting, even where a message asks to choose one "in settings" (product owner, 17.12.2026). Not possible as referent only, or while an acting person performs your duties.
  - Source: -1752433352, -30, schrift
- **Browser notifications for calls** - so a call is not missed when the web tab is inactive; a call reaches only those with Schrift open in a browser or logged into the app.
  - How to switch it on: allow browser notifications (exact path not described in the help).
  - Source: -1752433352
- **Every path (by hand, template, rule, API, import):** [Call a colleague, a counterparty or a document's guest](../functions/people.md#call-a-colleague-a-counterparty-or-a-documents-guest)

### "Discuss this document by voice"
**Goal behind it:** quick talk with the people working on it.
- **Call from a document or task** - button next to "Надіслати"; window "Подзвонити" prefilled with people who have access (up to 5 by name, more as "Робоча група"); adding a person without access adds them to the working group (needs the right to open access); event "Дзвінок" afterwards.
  - How to switch it on: call button in the document or task header.
  - Source: -1752433352, -4, -8
- **Document guest** - a contact with guest access in the working group can be called; the guest sees "Вхідний дзвінок", "Прийняти"/"Відхилити"; if not on the page, a missed-call event.
  - How to switch it on: same window.
  - Source: -1752433352, -13
- **Every path (by hand, template, rule, API, import):** [Call a colleague, a counterparty or a document's guest](../functions/people.md#call-a-colleague-a-counterparty-or-a-documents-guest)

### "Hold a meeting, also with people who have no Schrift account"
**Goal behind it:** a big call people join themselves.
- **Group call** - "Додати учасника" during a call, up to 500 participants.
  - Source: -1752433352
- **Meeting by Room ID** - up to 500 employees and 10 guests; share the Room ID or link; participants join at the agreed time.
  - How to switch it on: mobile/desktop "Дзвінки" -> "Дзвінок" -> "Створити Room ID" / "Підключитися з Room ID"; web "Створити" -> "Дзвінок" -> "Запросити на зустріч (Створити Room ID)" / "Підключитися з Room ID".
  - Source: -1752433352, -30
- **Guests without an account** - "Гостьове посилання" (guest link) opened in a browser; the guest enters a name and waits; participants press "Допустити" or "Відхилити"; the meeting ends for guests when all employees leave.
  - How to switch it on: copy the guest link when creating the meeting or in its details; the organizer (desktop or web) can set "Впускає лише організатор" (only the organizer admits) and "Співробітники інших компаній входять без очікування".
  - Source: -1752433352
- **Screen sharing** - "Поділитися екраном" (desktop: whole screen or a window), "Показати екран" (web), mobile; guests can share too.
  - How to switch it on: button in the call window.
  - Source: -1752433352
- **Calendar invitation** - on "Зберегти" invited participants are notified in the web and mobile app, and the event books their time.
  - How to switch it on: "Календар" -> new event with participants.
  - Source: 184613143
- Practice: [P27 Meeting minutes with follow-up assignments](../best-practices.md#assignments-meetings-and-recurring-work)
- **Every path (by hand, template, rule, API, import):** [Hold a meeting by Room ID, also with people outside Schrift](../functions/people.md#hold-a-meeting-by-room-id-also-with-people-outside-schrift)

## E-mail, mobile and support

### "Handle e-mail together with colleagues"
**Goal behind it:** letters are shared and discussed like documents.
- **E-mails as objects** - after at least one mailbox is connected, letters can be shared and discussed inside and outside the company.
  - Source: -46
- **Read receipts** - the sender sees when each recipient read the letter in the details of the send event.
  - Source: -46
- **Internal delivery** - if all recipients are known in company data, the letter is processed inside Schrift and does not pass through the mail server.
  - Source: -46
- Practice: [P17 Receiving incoming e-mail](../best-practices.md#incoming-e-mail-and-appeals)
- **Every path (by hand, template, rule, API, import):** [Business e-mail on a position: connect a mailbox, send through it](../functions/people.md#business-e-mail-on-a-position-connect-a-mailbox-send-through-it)

### "Stop spam for the whole company"
**Goal behind it:** clean mail without losing partners' letters.
- **Company spam filter** - by full address (exact match), domain or part of it (@example.com, ample.com), case-insensitive; shared by the whole company; tab "Історія змін" shows who changed what; spam is deleted after 30 days.
  - How to switch it on: hover over the folder "Спам" -> settings icon. Letters are marked as spam by an employee with the role "Зовнішні комунікації", not by every user (product owner, 17.12.2026).
  - Source: -46
- **Spam Score threshold** - default 6. If the mail server moves spam itself, those letters do not reach the "Спам" folder in Schrift.
  - How to switch it on: "Акаунт компанії" -> mail integration section.
  - Source: -46
- **Counterparty addresses are trusted** - an address in an external contact's data is never filtered as spam; to filter it, remove the address or deactivate the contact.
  - Source: -46, -22
- Practice: [P17 Receiving incoming e-mail](../best-practices.md#incoming-e-mail-and-appeals)

### "Work from my phone"
**Goal behind it:** see incoming, reply, call, sign on the go.
- **SCHRIFT mobile app** (iOS, Android) - home page "Активність" with filters "Розібрати", "Переписка", "Усі події"; swipe or long-press a row for quick actions (details, message, "Відкрити доступ"); write from the row, the "Події" tab or the object header; "Чати" -> "Створити чат"; calls and meetings.
  - How to switch it on: install from App Store / Google Play.
  - Source: -30, -24, schrift
- Signing in the app and which keys work there: ["Sign from the phone in the mobile app"](signing.md#sign-from-the-phone-in-the-mobile-app).
- **Every path (by hand, template, rule, API, import):** [Mobile push and the badge](../functions/people.md#mobile-push-and-the-badge)

### "Ask support or report a bug"
**Goal behind it:** help without leaving Schrift.
- **Can support see our company?** - in a company without encryption, authorized Schrift support employees can enter the company and see its data. This access is strictly regulated by Schrift's internal procedures. In a company with encryption it is technically impossible: support cannot enter it. For details, refer the client to the support chat.
  - Checked against the product (24.12.2026).
- **Support chat** - created automatically in every new company; find it by the contact "Команда тех.підтримки" or quick search; UX/UI suggestions from the avatar menu.
  - How to switch it on: always there.
  - Source: -5, schrift

### "Can our own system post messages into Schrift?"
**Goal behind it:** an external system writes and reads correspondence.
- **External API** - send messages and notes to documents, tasks and events, create chats, open access, read the event feed, mark events read; recipients can be departments, organizations, recipient groups or the working group.
  - How to switch it on: external API option plus an API key.
  - Source: api-operations, api-concepts
