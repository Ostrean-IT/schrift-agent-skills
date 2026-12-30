# Install the encryption agent

**Asks like:** як встановити агент шифрування, де взяти ключ для агента, нужен ли свой сервер для шифрования, агент не підключається, агент у хмарі або в дата-центрі, яким має бути комп'ютер, что такое API-ключ агента
**In short:** The agent is your own program that runs in Docker on your computer or virtual machine and holds the keys. Keep a copy of its folder at once and a key backup after encryption: if the keys and every copy of them are lost, the encrypted data cannot be restored by anybody.
**Not this:** buying the add-on -> `encryption-add-on.md`; checking or moving a working agent -> `move-or-check-encryption-agent.md`; Schrift itself on your server -> `own-server.md`.

## Where
Key and status: "Адміністрування" -> "Акаунт компанії" -> tab "Безпека". Connection: the agent's own page on the computer where it runs. API: look for the operation in the OpenAPI file.

## Who can
The key is created by those who may change "Загальні налаштування" (by default only the owner). Installing needs a person who administers computers.

## Before you start
- Buy the add-on first (`encryption-add-on.md`).
- A computer that is always on, with internet. amd64 with Docker Engine 25 or newer; no incoming ports are needed. The image is built for amd64 only; according to the help center a Mac with Apple M1 or newer and Docker Desktop also fits - try it there before you encrypt.
- **Another way:** no computer of your own is needed: the agent may run on a virtual machine in a data centre or cloud. A container service fits only with a permanent folder for the agent. According to the help center choose a server in Germany, close to the Schrift servers, and for up to 20 employees 1 vCPU, 1 GB of memory and 10 GB of disk; for a larger company ask Schrift support.
- The install files are in the help center article about Schrift Encryption (the link "Детальніше" in the encryption block is shown only before the purchase); the settings need "ID компанії" from "Інформація про компанію".

## Already filled in
none

## Steps
1. On "Безпека" press "Отримати API-ключ доступу", then "Скопіювати". The key is shown only now: keep it in a safe place, step 7 asks for it again.
2. Put docker-compose.yml and settings.env into one folder. In settings.env fill the address (https:// and your company domain), the company ID and the agent folder. Start: `docker compose -p encryptionagent-<ID> -f docker-compose.yml --env-file settings.env up -d`. It starts again together with Docker.
   Open the agent page on that computer: http://localhost:5014. It is not reachable from other computers; for a virtual machine, according to the help center, use an SSH tunnel: `ssh -f -N -L 5014:127.0.0.1:5014 root@<IP>`.
3. In "Підключення агента" paste the key and press "Підключити". The agent creates the encryption keys itself. Own keys ("Використати власні ключі") can be set only while there are no keys and the data is not encrypted.
4. On "Безпека" wait for "Агент шифрування підключений до сервера та готовий до роботи".
5. Copy the agent folder to a safe place: until the data is encrypted the agent refuses to make a key backup.
6. "Розпочати шифрування".
7. After it ends, on the agent page "Зберегти резервну копію ключів": enter the same access key and a password of 12 characters or more. Keep file and password apart from that computer.

## What it does not do
- Installing does not encrypt data by itself.
- The company's documents stay in Schrift, not on the agent computer. Its folder holds the keys, the agent's logs and, with connected mailboxes, letters it has received (processed ones are removed after about 30 days).
- "Надсилання журналу в Schrift" is **on by default**: the agent's log goes to Schrift. Switching it off on the agent page lasts only until the agent restarts.

## What happens by itself and to others
The installed update service checks for a new version every minute and updates the agent; keys and settings stay.

## Limits
One agent installation per company works at a time. One agent key exists at a time.

## Undo
Before encryption starts the agent can simply be stopped and the key removed with "Видалити ключ". After it, decrypt first (`encryption-add-on.md`).

## Related
- needed first: `encryption-add-on.md`
- later: `move-or-check-encryption-agent.md`
