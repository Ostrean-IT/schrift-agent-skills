# Which legal entity signs

**Asks like:** у нас два ТОВ, від якої фірми підписується договір, как выбрать юрлицо при подписании, ключ іншої організації не приймає, червоне «Оберіть організацію»
**In short:** The organisation of a signature is fixed on the row and a Ukrainian key of another organisation is refused, not just warned about. A personal key without any organisation code also passes when its personal code is the signer's, but in a Вчасно or ПТАХ document only for a sole proprietor whose code stands on the row.
**Not this:** the organisation as a party of the document -> the parties block of the card; the seal itself -> `seal.md`.

## Where
- Document -> "Процес підписання" -> expand the row; the organisation choice is on the row.
- API: look for the operation in the OpenAPI file.

## Who can
- Whoever can edit the route -> `send-for-signing.md`; a locked row - only after a person with "Особливі права в документах" opens the lock.

## Before you start
- In an ordinary document the choice appears only when the company has more than one organisation with an identification code and the row requires КЕП/УЕП or is a "Печатка" row. The signer may be any position of your company, not only yours. Not offered in an "Альтернативне виконання" row.
- Rows for Вчасно or ПТАХ always need an organisation, only one connected to that service; a missing one is marked "Оберіть організацію".
- Employee and organisation codes in the directories must be right: they are compared with the key.

## Already filled in
- The organisation follows the signer's position; choosing another is optional; only another one is shown next to the name, and ✕ returns the signer's own.

## Steps
1. Expand the row before signing.
2. Pick the organisation that must sign.
3. Sign: a seal - with the seal key of that organisation; a personal signature - with a key that carries that organisation's code, or with the signer's personal key that carries no organisation code.

## What it does not do
- It does not change the parties of the document.
- It does not let a Ukrainian key of another organisation through; a European key is not compared, and a cloud key is not compared before signing (see Limits).

## What happens by itself and to others
- A key with an organisation code is compared by that code only: the personal code of its owner is not checked, so look at the name in the signature details.
- A personal key without an organisation code is compared with the code, when filled, that the employee directory holds for the person now acting on the position: the substitute while there is one. A referent's own personal key is therefore refused; they need a key with the organisation code.
- An empty code in the directory can be filled from the key used for signing.
- Mismatch messages: "Ідентифікаційний код організації в ключі підпису не збігається з ідентифікаційним кодом організації посади підписанта в орг. структурі" and "Ідентифікаційний код у ключі підпису не збігається з ідентифікаційним кодом підписувача, зазначеним у довіднику співробітників".

## Limits
- After signing with a cloud or European key compare the name and the codes in the signature details yourself.

## Undo
- Before signing, pick another organisation. After signing: `cancel-own-signature.md` first.

## Related
- usually next: `seal.md`
- usually next: `sign-off-position.md` - signing for a position you do not hold
