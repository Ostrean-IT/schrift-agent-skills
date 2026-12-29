# Text editor: saved phrases, links, voice, video

**Asks like:** зберегти типове формулювання, шаблон фрази, вставити посилання в текст, диктувати голосом, додати відео з YouTube, смайлики, збільшити вікно, вставить ссылку на слово
**In short:** The text field of messages and descriptions can keep your own phrases, turn a selected word into a link, take dictation and hold a video. Saved phrases are personal: colleagues do not see them.
**Not this:** sending the message -> `write-message.md`; a letter -> `../mail/write-letter.md`; a Word file is edited in another editor.

## Where
- The toolbar of the text field, in messages and descriptions of documents and tasks. In a narrow field some buttons are behind "...". Some small windows, such as a reminder, have fewer buttons.
- API: look for the operation in the OpenAPI file.

## Who can
Whoever may write in the field.

## Before you start
**Does not work when:** the browser has no speech recognition: "Голосове введення" then cannot take dictation. Use another browser.

## Already filled in
Dictation expects the language of your interface.

## Steps
1. Save a phrase: select the text -> "Зберегти формулювання".
2. Insert a phrase: put the cursor in place -> "Вибрати збережений текст" -> find it by the search -> click it.
3. Make a link: copy an address, select the words and paste over them (Ctrl+V or Cmd+V): the words stay and become a link. It works for one address without spaces that starts with http://, https://, ftp://, ftps://, mailto: or www. Or use "Вставити посилання".
4. Dictate: "Голосове введення", speak, then "Зупинити голосовий набір".
5. Add a video: "Вставити відео" -> paste its address, for example from YouTube.
6. Other buttons: "Емодзі", "Збільшене вікно" for a long text, "Перегляд коду" for the HTML of the text.

## What it does not do
- A saved phrase keeps only the text, without its formatting.
- The same phrase is not saved twice: "Такий шаблон вже існує".
- A video is added by its address only; a video file is attached as a file -> `../files/add-or-create-file.md`.
- According to the help center, pasting an address over selected words makes no link in the Word editor.

## What happens by itself and to others
none

## Limits
Videos of YouTube, Vimeo and Dailymotion are shown inside the text; for another service give a link.

## Undo
- **Cannot be undone:** the delete icon beside a phrase in the list removes it at once, without a question. Save the phrase again if needed; texts where it was used do not change.
- Ctrl+Z takes back the last change in the field until the text is sent.

## Related
- `write-message.md`
- `change-or-delete-message.md` - correct a sent text
