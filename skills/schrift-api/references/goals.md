# From a goal to records

Open this when the person names a problem or a result, not an action ("contracts get lost", "I want to see what is late", "set it up for us"), or when the first record you took answers the letter and not the purpose. Find the goal, read its records in this order, stop when the goal is reached. `!` is what people find out too late: it must be in your answer when the case touches it.

A goal that needs a change of rules, templates or access of many people also needs [change-setup.md](change-setup.md).

`Experience:` names a record of how companies carried this into Schrift and what went wrong (`records/implementation/`). Read it after the records of the actions, for the order and the questions to ask; every action it names is told from its own record.

## Documents reach the end

- **Contracts are agreed and signed without being carried around.** What hurts: they get lost, wait, are signed too early? -> `signing/send-for-signing`, `signing/order-and-stages`, `signing/auto-sending`, then for every contract `automation/template-route` or `automation/rule-signers`. `!` the order of stages holds nobody by itself -> `signing/mandatory-approver`. Experience: `implementation/approval-matrix-where-to-keep`.
- **Nothing leaves without a certain person.** -> `signing/mandatory-approver`, `automation/rule-access`. `!` what happens when that position is vacant.
- **A signature arrives in time.** -> `signing/signing-deadline`, `tasks/reminders`, `communications/email-notifications`; who is late: `analytics/reports`. `!` a deadline alone writes to nobody.
- **The other side signs and we have the signed copy.** Do they use Schrift, Вчасно, M.E.Doc or nothing? -> `signing/outside-signer`, or `partners/partner-in-schrift`, `exchange/vchasno-send`, `exchange/medoc-send`; then `signing/legal-force-of-signatures`, `documents/download-with-signatures`. `!` the row has to be sent, not only added. Experience: `implementation/counterparty-signer-and-links`.
- **A mistake was found.** Is it signed, registered, already with the other side? -> `documents/edit-signed-or-registered`, `signing/signatures-after-change`, `signing/recall-from-signing`. `!` which signatures fall.
- **Paper and lost originals.** -> `documents/create-document`, `registration/register-document`, `registration/journals`, `documents/amounts-and-validity-dates`.

## The company keeps order

- **Incoming letters and documents reach the right person.** -> `mail/receive-letters`, `mail/letter-to-document`, `registration/journals`, `signing/resolutions`, `tasks/task-for-document`. From Вчасно: `exchange/vchasno-incoming`; experience: `implementation/incoming-from-vchasno-to-owner`.
- **Everybody creates documents the same way.** -> `automation/create-template`, `automation/template-access`, `documents/create-without-template`, `directories/required-and-restricted-fields`. `!` a new template changes nothing in documents already made, but new fields of a changed one reach them. Experience: `implementation/required-field-without-stopping-work`, `implementation/dependent-lists-and-document-link`; from tags to lists in a working company: `implementation/switch-running-company-to-lists`.
- **A register with amounts and terms.** -> `documents/amounts-and-validity-dates`, `directories/own-fields`, `documents/saved-filters`, `documents/export-list`. `!` the file holds only the first 300 documents.
- **A document is found again.** -> `documents/find-documents`, `documents/search-everywhere`, `documents/document-vanished`.
- **The right people see it, the others do not.** Who must see, and who must not? -> `documents/who-has-access`, `registration/journal-readers`, `documents/confidential-documents`, `documents/close-access`, `automation/rule-access`. `!` access closed in one place may stay open through a role, a journal, a substitution or a guest link.

## Work gets done

- **What I ordered is done on time, and I see it.** -> `tasks/give-task`, `tasks/task-for-document`, `tasks/accept-result`, `tasks/reminders`; the whole team: `tasks/kanban`, `analytics/reports`.
- **The head learns about late work without checking.** -> `tasks/reminders`, `communications/email-notifications`, `analytics/reports`; nothing built in fits: `api/ai-does-work` (an AI tool on its own schedule, no programmer), `api/webhooks`. `!` a message about a document opens it to the receiver. Offer to deal with those already late now.
- **Work that repeats.** -> `tasks/repeating-task`, `calendar/repeating-meeting`, `api/ai-does-work`. `!` a task has no repeat setting.
- **Less noise.** -> `communications/incoming-feed`, `communications/notify-or-silent`, `communications/email-notifications`.

## People change, work stays

- **A new person works from the first day.** -> `people/create-employee`, `people/assign-person-to-position`, `people/give-role-to-position`, `people/invite-employee`. `!` the invitation needs a current position.
- **Somebody leaves.** -> `people/employee-leaves` (it names the order), `people/hand-over-position-work`, `mail/mailbox-of-leaver`. `!` open rows and rules that name the position. Experience: `implementation/leaver-open-rows`.
- **Somebody is away.** -> `people/employee-goes-on-vacation`, `people/substitute-during-absence`. `!` the substitute gets every right of the position, signing too, unless reduced in the window.
- **Exactly the needed rights.** -> `people/who-manages-structure-and-roles`, `people/create-role`, `people/give-role-to-position`, `people/missing-section-or-button`.

## Start, connect, protect

- **"We bought it, set it up".** What must work first? -> `people/set-up-new-company`, then the goal they named, then the next one. A company that already works: experience `implementation/read-current-setup` first; after the first real documents `implementation/first-weeks-after-launch`.
- **Accounting or another program works with Schrift.** Which data, in which direction, who enters it today? -> `api/get-key`, `api/create-objects`, `api/read-changes`, `api/directories-sync`, `api/webhooks`. Experience: `implementation/accounting-system-creates-documents`; structure and people from it: `implementation/structure-sync-from-accounting`.
- **An AI helps us.** -> `api/ai-does-work`, `api/connect-claude-chatgpt` or `api/own-ai-assistant`, `api/key-rights-and-visibility`. `!` a writing key without the mark "Для ШІ" is held back from nothing irreversible; the mark cannot be added later.
- **Our data is safe.** From whom: strangers, colleagues, the vendor? -> `account/security-for-auditor`, `account/require-two-factor`, `documents/confidential-documents`, `company/encryption-add-on`. `!` the two-factor switch acts on everybody at once and can stop API keys; encryption stops mail intake.
