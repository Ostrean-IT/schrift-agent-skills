# Writing company settings through the API

Open this file before any write to the company's setup through the External API: templates and their routes, files and e-mail templates, mailing rules, send groups, attributes, document and e-mail types, other dictionaries, custom tables and functions, custom states, company settings and profile (language, invoice recipients, sealed invoices and acts), quality score weights, spam rules, journals, roles and department administrators. Find your operation by its `operationId` below and do its checks; they add to "Prepare - approve - roll back", "Irreversible operations" and "Checks at the moment of a change" in `SKILL.md`, they do not replace them.

**After the release.** Operations or sections marked "(after the release)" are not open on every Schrift server yet. When such an operation answers 404 or 405, tell the user it is not available on their server yet and offer the same change in the web app, with the same checks as steps.

**Every write here.** Read the object first and keep what you read: it is the way back. After the write, read it back and compare it with the request; report every field the server changed or dropped. After an error answer, read the object or the list again before repeating: the change may already be saved.

## Document templates

- **`CreateTemplate`, `CopyTemplate`:** a new template is not offered to anyone until `TemplateEnable` is true. Read it back; tell the user nobody can pick the template yet and ask whether to switch it on (`UpdateTemplate` `TemplateEnable=true`).
- **`CopyTemplate`:** the server does not check the copy's name. Before copying, list templates of the same direction and check that the name is free.
- **`UpdateTemplate`, `CreateTemplatePlanItem`, `UpdateTemplatePlanItem`, `DeleteTemplatePlanItem`:** documents created earlier keep their subject, route, files, tags, recipients and values. Say this before the write; when the user expects them to change, count those still in work.
- **`UpdateTemplate` (`SpecificationTypes`, a type removed):** count the template's documents that have rows of that table type; say those rows become hidden in all of them at once (kept, not deleted).
- **`UpdateTemplate` (`AddLinkPropertyIds`, `PropertyRules`, `AdditionalDocumentTypeIds`):** the change acts at once on documents created earlier. For a mandatory attribute, count the template's unregistered documents where it is empty: their registration will be refused.
- **`UpdateTemplate` (`DeleteLinkPropertyIds`, `DocumentTypeId`, `AdditionalDocumentTypeIds`):** read the template's attribute editing conditions first and show which will be erased; linking the attribute again does not bring them back, so keep them for the user.
- **`UpdateTemplate` (`IsActive=false`, `TemplateEnable=false`):** for `IsActive=false`, list automation rules whose "Змінити документ" step sets this template; their whole step stops applying on project documents. Show them and ask. Also say that `CreateDocument` with this template, "Копіювати документ" and rule steps still create documents with an archived or switched-off template.
- **`UpdateTemplate` (`Accesses`, `AccessPositionIds`):** read the current list and send the whole list. Count the positions that lose the template (they can no longer create by it or switch a document to it); an empty list opens it to everyone.
- **`UpdateTemplate` (`JournalId`, `RegisterPositionId`):** the journal and the registrar can be replaced, never cleared; null changes nothing. Before setting the registrar, check that this position has the registration right in the template's journal; without it the template's documents stall on that position. Say it and ask.
- **`UpdateTemplate` (`SpecificationTypes[].IsMandatory`), `UpdateSpecificationType` (a mandatory column):** registration of new documents - by the route and automatic too - is refused while the table is empty. Say it and ask.
- **`CreateTemplatePlanItem`, `UpdateTemplatePlanItem`:** the row's kind drops the participants and settings it does not take. Read the row back (`ListTemplatePlanItems`) and compare participants and roles with the request. Before changing a row's kind, list what the new kind drops; a signing row stays in the signing block.
- **`CreateTemplatePlanItem`, `UpdateTemplatePlanItem` (no `Stage`):** a row without a stage acts at once in every new document. Send a `Stage` unless the user asked for "at once"; read back `Stage` and `IsLaunchImmediately`.
- **`CreateTemplatePlanItem` (registration, action or SEV OVV rows):** say a registration or action row of a template never reaches documents; a SEV OVV row does nothing while the company's SEV OVV exchange is off - check it.
- **`CreateTemplatePlanItem`, `UpdateTemplatePlanItem` (executor given by a formula):** such a row is skipped when a document switches to this template (`UpdateDocument` `TemplateId`, a rule step); only the creation form in the web app takes it. Say it.
- **`CreateTemplatePlanItem`, `UpdateTemplatePlanItem` (a signing row with a code, a counterparty as executor):** read the counterparty; when its code is empty, say the write fills the code and the country in the counterparty card, and ask.
- **`DeleteTemplatePlanItem`:** read the row and give its values as the way back (create it again); nothing restores it, and existing documents keep their row.
- **`DeleteTemplate`:** read the template, its route rows and files and keep them; nothing restores it. Offer `UpdateTemplate` `IsActive=false` instead.

## Template files

- **`CreateTemplateFiles`:** every added file is a main (signed) file, and its description is always empty, even when one was sent. Read `ListTemplateFiles` after adding and set descriptions by `UpdateTemplateFile`.
- **`UpdateTemplateFile` (new content):** download the current file first and keep it. Documents that already have the file keep the old version; only new ones get the new text.
- **`UpdateTemplateFile` (properties):** a field left out keeps its value; an empty `Description` erases the old one. Send `Description` only to change it; read the file back.
- **`DeleteTemplateFile`:** download the content and keep it; nothing restores the file. New documents no longer get it, existing ones keep theirs.

## E-mail templates and mailing rules

- **`CreateEMailTemplate`, `CopyEMailTemplate`:** nobody can pick the template until `EMailTemplateEnable` is true. Read it back and say so; a copy does not take the mailing rules of the original. Before copying, check the name is free: two templates with one name refuse every later save of either.
- **`UpdateEMailTemplate` (`IsActive=false`):** list the template's mailing rules (`ListTemplateEMailItems`) with the state of their campaigns; running ones keep sending - archiving does not stop them.
- **`UpdateEMailTemplateText` (`ReplacePendingLetters`):** read `RunningMailingRuleIds` first. When it is not empty, ask about `ReplacePendingLetters` and name the effect: letters waiting to be sent are cancelled for good and recipients get the new text.
- **`UpdateEMailTemplate` (`DefaultLanguage`):** every new e-mail written from the form takes that language's subject and text. Say it.
- **`UpdateEMailTemplate` (`IsDefault`):** the mark is cleared only on templates the key's position sees. After the write, list templates and count those still marked default.
- **`UpdateEMailTemplate` (`Targets`):** read the current recipients of "Доступ до листа" and send the whole list; they get a copy of every new e-mail from the template.
- **`UpdateEMailTemplate` (`AccessPositionIds`):** count the positions that stop seeing the template; a restricted template is hidden from other administrators of the dictionary too.
- **`DeleteEMailTemplate`:** read the template and its language texts and keep them; nothing restores it. Offer `IsActive=false` instead.
- **`CreateTemplateEMailItem`:** letters of a mailing rule go to people. Before the write, show in words who gets them (the person filter `EMailItemProcessFilter`), from which position (`ExecutorPositionId`), by which template and in which language, and who gets a copy of every letter (`Targets`; only copy and access roles are kept); if you find no way to count the recipients in the OpenAPI file, say that you could not count them. The template must be of a mailing e-mail type. The new rule sends nothing until its campaign is started in the web app; say it, and read the rule back (`GetTemplateEMailItem`).
- **`UpdateTemplateEMailItem`:** read the rule first (`GetTemplateEMailItem`) and keep it as the way back. When its campaign `Status` is scheduled, running or paused, a change of the template, filter, sender, language or copy recipients can reach letters still to be sent: show the change next to the current values and ask. A new `EMailItemProcessFilter` replaces the whole filter - send it complete. `EndDate` cannot be cleared (null keeps it): for no end send a far future date. `Targets` and `TestEmails` replace the whole list. The update does not start, pause or stop the campaign; that is done in the web app.
- **`DeleteTemplateEMailItem`:** read the rule with its filter and recipients and keep them; nothing restores it. A scheduled, running or paused campaign ends with the rule. Offer `UpdateTemplateEMailItem` `IsActive=false` instead (refused while the campaign is scheduled, running or paused: it is paused and finished in the web app first).

## Send groups

- **`CreateSendGroup`, `UpdateSendGroup`:** check that every participant is active (position, department, contact, counterparty, nested group). One inactive participant is accepted now and refuses sending and registration later. After the write read `GetSendGroup` and compare each action's due date, subject, participants and roles with the request.
- **`UpdateSendGroup` (members):** list where the group is a receiver - templates, rule steps, attribute accesses; every participant of all its rows gets access in future actions there. Say it before the write.
- **`UpdateSendGroup` (`IsActive=false`), `DeleteSendGroup`:** count the templates, e-mail templates, rule steps and attribute accesses that name the group; new actions with it are refused and rules get configuration errors. Ask. `DeleteSendGroup` removes an unused group for good and only deactivates a used one: read `GetSendGroup` first and keep it.

## Table types (specifications)

- **`UpdateSpecificationType` (`Columns`):** documents that already have this table keep the old structure; count them and say it. Send the whole `Columns` list read by `GetSpecificationType`.
- **`UpdateSpecificationType` (a total written into a field):** once a total goes into an attribute or "Сума документа", the API, rules and templates stop writing that field in documents with rows. Count those documents and say it.
- **`UpdateSpecificationType` (calculation columns):** saved amounts are not recalculated until the inputs of a row change. Say it.
- **`UpdateSpecificationTypeActive` (false):** templates whose `SpecificationTypes` include the type keep adding it to new documents; list them - it is removed there by `UpdateTemplate`.
- **`DeleteSpecificationType`:** read `GetSpecificationType` first. When `Removable` is false, do not call it and offer switching the type off; when true, keep its columns as the way back.

## Company settings

- **`UpdateCustomerSettings`:** read `ListCustomerSettings` first and keep the old values as the way back. Send hours and other numbers as whole numbers: a fraction fails the whole call with an unexpected error and nothing is saved. Read back every key you sent.
- **`UpdateCustomerSettings` ("Вільна постановка задач", "Обмін інформацією без обмежень"):** the web screen changes these two together with the editing default; the API changes only the keys you send. To reproduce the screen, send both keys and the editing default explicitly.
- **`UpdateCustomerSettings` (`DefaultObjectSendGroupId`):** nothing reads this key now - neither the server nor the web app: new documents do not get the group by itself. Write it when the user asks, and say so in the same reply; to add the group to new documents, offer a template's "Доступ" or a rule step.
- **`UpdateCustomerSettings` (`ValidationDocumentType`, `IsPreApprovalUsed`, `CanUseInvalidatedAgents`, `CanUseInvalidatedEmployees`, `DefaultValidationTermDays`, `AllowImportQES`):** only the web app applies these; the server does not check them, so the API and integrations are not bound by them. Say it.
- **`UpdateCustomerSettings` (number length, display of the sender):** the numbers of all existing documents and tasks change their look, and search finds the new form only after reindexing. Say it and ask.
- **`UpdateCustomerSettings` (the ID prefix):** only objects created afterwards get the new prefix; numbering continues.
- **`UpdateCustomerSettings` (visa, approval, review, group signing, resolution switched off):** this only hides menu items in the web app. Count the template route rows and rule actions of that kind: they keep creating such rows.
- **`UpdateCustomerSettings` (task term, working time, schedule):** due dates already given do not move, template rows keep their terms in days, and a shorter schedule does not re-check a saved term. Say it.
- **`UpdateCustomerLocale` (after the release):** only an owner of the company may do it; `CustomerLocale` is required. Besides the language, every record that still has its standard name gets the standard name of the new language, and the names and descriptions of the system roles and the names of the system position and employee and of the support employees and positions are set to the new language's defaults even when the company changed them; the change history does not keep those. Changing the language back returns the standard names, but not the company's own names of system records. Read and keep the names of the system roles and records first, say it and ask. In a company with encryption only the language changes.
- **`UpdateCustomerInvoiceRecipients` (after the release):** the list replaces the saved one and cannot be empty. The server does not check the ids: take them from the company's positions, read the current list (`GetCustomerInvoiceRecipients`) first and back after the write.
- **`UpdateCustomerBillingSealedDocuments` (after the release):** the whole setting is replaced: read `GetCustomerBillingSealedDocuments` and send it back with the change - a left-out `ReceiveSealedInvoices` or `ReceiveActs` switches receiving off. `ActFrequency` is 1 (an act a month) or 2 (an act a quarter); any other value is refused. Positions must be among `ListBillingSealedDocumentsAvailablePositions`. Acts are made only for periods that end after `ReceiveActs` was switched on: switching it off and on again loses the acts of the periods in between for good - say it and ask.
- **`UpdateQualityScoreWeights` (after the release):** all five weights are replaced and a left-out weight is 0, which switches its indicator off; whole percents adding up to 100. Read `GetQualityScoreWeights` and send all five. The new weights act from the current month; past scores do not change.
- **`CreateSpamRule` (after the release):** letters from matching senders are marked as spam from now on. Always send `SpamRuleType`. When a rule with the same name and type exists, no second one is made: that rule is switched on and its id returned - read `ListSpamRules` with inactive ones first and say which happens.
- **`UpdateSpamRule` (after the release):** without `SpamRuleType` the type stays; the server does not look for another rule with the same name and type, so check the list first. Letters already marked stay marked.
- **`UpdateSpamRuleActive` (after the release):** always send `IsActive`: a missing value switches the rule off.
- **`DeleteSpamRule` (after the release):** the rule is deleted for good with its usage count, and letters it marked stay marked. Read it and keep it; offer `UpdateSpamRuleActive` `IsActive=false` instead.

## Attributes

- **`UpdateProperty` (`IsExternalVisible` true):** partners and guests will see the values in every document, and the choice locks with the first value. Say it and ask.
- **`UpdateProperty` (`IsMandatory` true), `UpdatePropertyActive` (true on a mandatory attribute):** count the documents in work of the attribute's linked types where it is empty - they move on up to registration and stop there. Show the count and ask.
- **`UpdateProperty` (`Accesses`):** read the current list. Leave the field out to keep it; otherwise send the full intended list - it replaces the set. An empty list removes the restriction: send it only when the user asked. The list must hold a position, a department or an organization; with only send groups or formulas nobody can edit the field - say so.
- **`CreateProperty`, `UpdateProperty` (`Accesses`, `ModifyConditionGroup`, `SelectFormula`) on attributes of counterparties, contacts, employees, departments, dictionaries, folders or tasks:** these settings do not stop writes through the API or other paths outside the screen. Say it.
- **`UpdateProperty` (`IsLinkingByRecord`):** list the records the attribute is linked to now and which of them have no value - they lose the link. Show and ask.
- **`UpdateProperty` (`LinkObjectType`, or `IsLinkingByRecord` switched on):** list the templates where the attribute has editing conditions; the ones that no longer apply are erased for good. Say it and ask. `UpdatePropertyActive` false also deletes all of its template conditions, and true does not bring them back.
- **`UpdateProperty` (`ModifyConditionGroup`):** pass `LogicalOperator` in every group, match each `ComparisonOperator` to the field type and put the value in the field of the attribute's type - a wrong operator stops automation on the documents that have the value; read the conditions back.
- **`UpdateProperty` (`SelectFormula`):** count the documents whose dependent values would be cleared when the parent field changes; ask when the number is not zero.
- **`UpdateCustomDictionaryValueActive` (false), `UpdateCustomDictionaryValueDefault` (false) (after the release):** no other value becomes default. Ask which value to mark. Always send `IsDefault` explicitly: a missing body marks the value default.

## Document types, e-mail types and other dictionaries

- **`CreateDocumentType`, `UpdateDocumentTypeSettings` (name):** compare the name with `ListDocumentTypes`, ignoring case and spaces at the edges; on a near match, show it and ask.
- **`UpdateDocumentTypeSettings` (`Mapping`) and the `Mapping` of e-mail types (and, after the release, of calendar, event and valuable types):** a sent value replaces the whole string. Read the current one and the names of the other types, list the elements that are part of other external names, show the full new string and ask: a wrong type gives incoming documents the wrong rules and route.
- **`UpdateDocumentTypeSettings` (`UseAmount`, `UsePeriod` false):** this only hides fields in the web app; the API and other paths still write amount and period.
- **`UpdateDocumentTypeActive` (false):** list the templates with this main type; rule steps, public signing and integrations still give the type. Say it.
- **`UpdateDocumentTypeActive` (false), `DeleteDocumentType`:** unless you find a way to read the Vchasno type table in the OpenAPI file, ask the user whether the type is chosen in "Типи документів Вчасно" of any organization; if so, name the new type there first - otherwise incoming documents silently change type, and with it their rules and route.
- **`UpdateEMailType` (`IsMarketing` false):** count the mailing rules that use templates of this type; they stop without letters and without an error. Show the count and ask.
- **`UpdateEMailTypeActive` (false):** templates can still be created with the type; count the e-mail templates of this type and say it.
- **Every delete of a dictionary record** (`DeleteDocumentType`, `DeleteEMailType`, `DeleteContactType`, `DeleteCustomStateType`, `DeleteCalendarType`, `DeleteCalendarEventType`, `DeleteCalendarEventLocation`, `DeleteLocation`, `DeleteMaterialValuableType`, `DeletePropertyGroup`, `DeleteProperty`; all but the document type, e-mail type and attribute after the release): name the record and that it cannot be restored; offer deactivation; ask.

### Other dictionaries (after the release)

- **`CreateCalendarType`, `CreateCalendarEventType`, `CreateCalendarEventLocation`, `CreateLocation`, `CreateMaterialValuableType`, and `CreateEMailType` (open now):** search the name in the list, inactive records included, ignoring case; on a match offer to switch that record back on.
- **`UpdateContactTypeActive` (false), `DeleteContactType`, `UpdateContactTypeDefault`:** the default mark moves to another type of the group by itself. After the write call `ListContactTypes` with the group's `ContactGroupId` and tell the user which type is default now. A switched-off type stays on existing contacts and `UpdateContact` still accepts it; only adding a contact with it is refused.
- **`CreateCustomStateType`:** the base state cannot be changed later, and the server accepts any. Ask the user for it and send `StateType` explicitly.
- **`UpdateCustomStateType` (description):** leave it out to keep it; an empty string erases it.
- **`UpdateCustomStateTypeActive` (false), `CreateCustomStateType` / `UpdateCustomStateType` (`Order`):** list the custom states of the same task state and name which becomes the lowest in order; when no active one is left, the state disappears from the task menu in the web app.
- **`UpdateMaterialValuableTypeActive` (false):** the type stays offered and accepted for new valuables. Say it.
- **`UpdateCalendarEventTypeActive` (false), `DeleteCalendarEventType`:** count the active event types left; with none, events cannot be created in the web app.
- **`UpdateCalendarTypeActive`, `UpdateCalendarEventTypeActive`, `UpdateCalendarEventLocationActive`, `UpdateLocationActive` (false):** existing events, calendars and valuables keep the record; the default calendar type cannot be switched off.
- **`UpdateTagActive` (false):** an archived tag still reaches new objects by rules, templates, inheritance and the API; list the rules that name it.

## Custom tables and functions (after the release)

Functions and tables act on live automation rules at once and without an error, and documents are not recalculated by themselves: say that only documents passing automation again (a change or a recalculation) get the new result, and count the documents the function touches.

- **`CreateCustomFunction`, `CopyCustomFunction`:** check the name in `ListCustomFunctions` first; afterwards address the function only by `CustomFunctionId`. A new function has no conditions and is true: write and read back its conditions before any rule refers to it. A copy keeps table, result, conditions and activity, and rules still refer to the original until changed.
- **`UpdateCustomFunction` (`TableId`):** send `ResultPropertyId` in the same request - `TableId` alone clears it - and pick it only from the columns of the function's table. Before unlinking a table (`TableId` 0), list the rules that use the function.
- **`UpdateCustomFunction` (`CustomFunctionConditions`):** send the whole condition tree, it replaces the old one; leave the field out to keep it; an empty root clears all and makes the function true. Pass `LogicalOperator` in every group, match each `ComparisonOperator` to the field type and put the value in the field of the attribute's type - a wrong operator stops the rules on the documents that have the value. Put conditions on one party or one row inside one function, and test on a document with two parties before switching it on. Before the write, count the documents that find no table row and work out the result for them; when typed text is replaced by a function in "contains", count matching documents before and after.
- **`UpdateCustomFunction`, `UpdateCustomFunctionActive`, table and row writes:** list every place that refers to the `CustomFunctionId`; offer `CopyCustomFunction` when only one place must change. Repeat a test after a short pause before calling the setup wrong.
- **`UpdateCustomFunctionActive` (false), `UpdateCustomTableActive` (false):** switching off does not stop evaluation. Stop it by references, conditions or the activity of rows, and say so.
- **`CreateCustomTableRow`:** a new row is inactive and functions do not see it. Say so; after the checks of the next bullet and the user's yes, call `UpdateCustomTableRowActive` true for each row, read them back and count the active ones.
- **`CreateCustomTableRow`, `UpdateCustomTableRow`, `UpdateCustomTableRowActive` (true):** an active row acts on live rules with every write: set it inactive while editing or say so; list its empty cells; before switching rows on, list repeated keys and overlapping ranges among the active rows. The row dates `StartDate` / `EndDate` are ignored: for a validity period use a date column with a function condition, or switch the row on and off on the day.
- **`UpdateCustomTableRowActive` (false), `DeleteCustomTableRow`:** count the active rows left; with none, work out the function's result for the documents and show it. Before deleting a row, keep its values and offer switching it off.
- **`UpdateCustomTable` (`AddLinkPropertyIds`):** an unsuitable attribute is skipped with success; read the columns back.
- **`UpdateCustomTable` (`DeleteLinkPropertyIds`):** find the column in the conditions and results of the table's functions (`ListCustomFunctions`), show them and ask. Ask too whether the user wants the column out of this table only or the attribute deleted from all tables (`DeleteProperty`).
- **`DeleteCustomTable`:** count its rows - all are deleted - and list the functions that use it; ask.
- **`DeleteCustomFunction`:** on a refusal, show the settings it names and ask before changing them.

## Journals, roles and department administrators (after the release)

- **`CreateJournal`:** nobody can register or read in the new journal yet: ask which positions get "Реєстрація" and "Читання". Typing a number by hand is allowed in it; only the journal card in the web app switches that off. Never send `AllowedManualNumeration` - the API refuses it.
- **`UpdatePositionJournals`, and `UpdateJournalPositions` (open on every server):** both rights are written as sent: a flag left out is false and takes that right away. Read the current rights first (`ListJournalPositions`) and send both `CanRegisterJournal` and `CanViewJournal` in every element, the one you do not change with its current value. A new functional position already has "Реєстрація" in every active journal of its department.
- **`UpdateJournal` (index), `UpdateJournalNumeration`:** read `GetJournal`, show the current expression, period and index next to the new ones, and say the sequence may restart from 1. Ask.
- **`MoveJournal`:** numbering continues the same sequence; only numbers given afterwards show the new department's code, and registered documents keep their numbers. Say it.
- **`UpdateJournalActive` (off), `UpdateJournal` (document kinds dropped):** count unregistered documents in "Автоматично" on the journal: each fails, notifies its owner and loses "Автоматично". Documents stay open to the journal's positions: if access must close too, first take "Читання" away (`UpdatePositionJournals`), then switch off. Ask.
- **`UpdatePositionJournals` (give "Читання"):** check the position is active and count the journal's documents, unregistered too, that it opens; access arrives in waves, up to an hour.
- **`UpdatePositionJournals` (take "Читання" away):** documents where the position took part in events stay open to it; ask whether to close them separately.
- **`UpdatePositionJournals` (take "Реєстрація" away):** count the position's active registration tasks and documents in "Іншою посадою" on this journal; show them and ask.
- **`UpdateRolePositions` (give):** a role given to a position does not reach its employees' assignments. List the position's assignments, ask which get the role, grant it by `UpdateAssignment` `AddRoles` and read back each assignment's `Roles`. Read the role by `GetRole` first: an archived role is accepted here, although the web app does not offer it - say so and ask.
- **`UpdateRolePositions` (take away):** the role leaves every assignment on that position at once, and giving it back to the position restores none of them. Count and name the assignments that hold it; ask. A refusal for one position leaves all of them unchanged.
- **`UpdateRolePermissions`:** the change acts at once for every holder. Count the employees whose assignments hold the role, show the permissions added and removed with the count, ask, and read back by `ListRolePermissions`.
- **`CreateRole`, `UpdateRole`:** compare the name, ignoring case, with all roles from `ListRoles`, archived ones too; when only letter case differs or the name is blank, ask. Renaming a role with `IsDefault`: a change of the company language resets its name - say it and ask.
- **`CreateDepartmentAdmin`:** read the roles of the position's assignments; when none has "Власник" or "Адміністратор", its employee loses access to organizations and other departments - say it and ask. Count the descendant departments it will administer. After the write, when `RoleIdToCheckAssignments` is set or `DepartmentAdminId` is 0, read the assignments' `Roles` and ask whom to grant.
- **`DeleteDepartmentAdmin`:** list this position's `ListDepartmentAdmins` records in child departments - they go too, and the role stays. Ask which to add again afterwards.
- **`UpdatePositionSendRules`:** read `ListPositionSendRules` and send all four flags per position. While "Обмін інформацією без обмежень" or "Вільна постановка задач" is on, the matching rule changes nothing, and switching the setting off makes old rules act at once - read both settings and say so. When a task rule goes without the matching informing rule, ask.
