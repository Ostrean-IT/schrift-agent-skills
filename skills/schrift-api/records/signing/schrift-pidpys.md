# Sign and collect signatures without a company: Шрифт.Підпис

**Asks like:** підписати файл безкоштовно без реєстрації, Шрифт.Підпис, public.ostrean.com, подписать документ онлайн без аккаунта, як видалити документ з сайту підпису, як забрати документи з Шрифт.Підпис у компанію, отправил на подпись через паблик, ошибка в файле после подписи на сайте
**In short:** A free public site: load files, sign them with your key and send others a link by e-mail, with no company or account. An unsent document lives only in this browser, and after the first signature the files are locked.
**Not this:** signing inside a company -> `sign-document.md`; sending a company document to a partner -> `outside-signer.md`; one link for everybody -> `public-signing.md`.

## Where
The site public.ostrean.com. An API key belongs to a company, and this site works without one: a program works with documents of a company instead (`../api/create-objects.md`).

## Who can
Anybody. Signing your own file needs no login. An e-mail is confirmed (a code or Google) at the first "Надіслати", a move to a company or a deletion. The window first checks that you are a person: until that passes, no letter with a code is sent.

## Before you start
- Any file format, up to 50 MB each. One signature covers all files of the document.
- You need your own certificate key; there is no picture signature for the author. According to the help center it can be a file, a cloud key or a token.

## Already filled in
none

## Steps
1. Load the files, check the subject.
2. Sign your own row, if your signature is needed.
3. Add signers by e-mail and press "Надіслати". Each gets a link and signs or refuses in the guest page, without an account.
4. Watch the states on the page: "Не надіслано", "Очікується", "Підписано", "Відмовлено".
5. On a signed row take «Протокол перевірки підпису» and «Завантажити підпис».

Wrong e-mail: "Скасувати запит на підпис" closes that link and removes the row; then add the right address. "Надіслати ще раз" repeats the letter, at most once a minute.

## What it does not do
- The author gets no letters about signatures or refusals: open the page and look.
- There is no signing order: everybody sent is asked at once.
- **Does not work when:** somebody has already signed - files and subject can then only be viewed and downloaded. For other files start «Новий документ».
- A signed or refused row is neither cancelled nor sent again. Your own signature is removed only while it is still in the browser, not after it reached the server.
- The same e-mail cannot be added twice, nor your own as another signer.

## What happens by itself and to others
- Your key stays on your device; the signature is made in the browser.
- An unsent document and your signature on it exist only in this browser: another device does not show them, and clearing the site data loses them.
- **Sends a message:** "Надіслати" sends each signer a letter with the link.
- Documents without activity are deleted after 365 days, with a warning 14 days before; one with unfinished signing is kept up to 90 days longer. Download what you need: files, signatures, protocols.
- "Продовжити у Шрифт" (after your own signature also «Зберегти в Шрифт») moves **all** documents of the confirmed e-mail into the chosen company; after that they are changed only in Schrift. It needs a Schrift account with the same confirmed e-mail, a sign-in by password (not through the company's own login), and a position that may receive documents from other companies.

## Limits
A company with an overdue payment cannot receive the moved documents.

## Undo
- **Cannot be undone:** "Видалити з сервера" deletes every document you created there with this e-mail, not only the open one. Signers are not told, keep their copies and can still sign them.

## Related
- usually next: `prove-signature.md`
- `../partners/partner-in-schrift.md` - exchange between companies
