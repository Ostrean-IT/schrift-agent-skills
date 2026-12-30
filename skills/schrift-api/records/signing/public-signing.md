# Contracts with many clients through one link

**Asks like:** один договір для всіх клієнтів по посиланню, публічна оферта на підпис, ссылка чтобы все подписали, збирати заявки від клієнтів, анкета з підписом
**In short:** A public link plus a signing row for everyone with the link. Anyone who gets the link can open the document, strangers too once it is forwarded.
**Not this:** a named person -> `outside-signer.md`; how copies differ from one shared document -> `group-signing.md`.

## Where
- Recipients -> tab "Загальний доступ" -> "Усі, хто має посилання" -> copy the link.
- Signing: row "Групове підписання" (each signs a copy) or "Спільне підписання" (all sign one document).
- API: look for the operation in the OpenAPI file.

## Who can
- The link: whoever may open access to the document. The signing row: whoever can edit the route -> `send-for-signing.md`.
- Not on the free tariff. Signature rows of these kinds also need the company setting "Групове та спільне підписання" (on by default).

## Before you start
- Remove from the document everything a stranger must not see.
- If it matters who signs, use a personal link for each person instead.

## Already filled in
none

## Steps
1. Prepare the files and your own signatures.
2. Add the group or joint row.
3. Create the public link and publish it.

## What it does not do
- Does not choose who may sign: a visitor confirms an e-mail (code or Schrift sign-in) and can sign.
- Does not make any attachment mandatory: there is no setting that forces a client to add a set of files.
- Шрифт.Підпис is another thing: a separate site, public.ostrean.com ("public"), that collects signatures from listed e-mails, not from anyone with a link -> `schrift-pidpys.md`.

## What happens by itself and to others
- **Opens access:** anyone with the link reads the document until the link is deactivated.
- A visitor who confirms an e-mail and enters their details to sign is saved in "Контрагенти" as a contact; an existing contact with the same e-mail is updated.
- With group signing each signer gets an own copy with the signatures already on the original; signing the same link a second time is refused. Those who signed the original get access to every copy, and with automatic sending on, the copy's other rows are sent too.
- After the first group copy the original does not become an ordinary draft again, so it is not numbered or registered (`group-signing.md`).
- What a person has downloaded stays with them.

## Limits
- An active group signing excludes other active signing rows, and the reverse.
- While your company is blocked for non-payment, people read by the link but cannot sign: "Дія тимчасово недоступна. Зверніться до відправника.", without the reason (`../company/renewal-and-debt.md`).
- **Not on production yet:** this ban. Today signing by a public link works in such a company too.

## Undo
- "Зупинити групове підписання" stops new signatures, not reading; deactivate the link to stop reading through it. Existing copies and signatures stay: whoever already signed keeps access to their own copy, and people added by name keep theirs.

## Related
- usually next: `group-signing.md`
- usually next: `signature-policy.md` - require keys
