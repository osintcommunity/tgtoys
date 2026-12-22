<p align="center">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="imgs/tgtoys-logo-light.png">
    <img src="imgs/tgtoys-logo.png" width="360" alt="TG Toys">
  </picture>
</p>
<p align="center"><code>#OSINTforGood</code></p>

TG Toys is a Telegram OSINT tool that runs in a local web panel. Search users,
groups and channels, pull the history of a channel or group, watch chats live,
get alerts for keywords, and follow one user across every group you share.
Emails, phone numbers, URLs, IPs, crypto wallets and invite links are extracted
from every message automatically.

<p align="center"><img src="imgs/dashboard.png" alt="TG Toys dashboard"></p>

## Install

You need Linux or macOS, Python 3.9+ and git.

```shell
git clone https://github.com/osintcommunity/tgtoys
cd tgtoys
./tgtoys doctor
```

The first run creates a `.venv` in the folder and installs the requirements.
`doctor` then checks the packages, your saved accounts, the connection to
Telegram and the port.

With pipx instead:

```shell
pipx install git+https://github.com/osintcommunity/tgtoys
tgtoys doctor
```

## Run

```shell
./tgtoys            # or: tgtoys, after pipx install
```

The panel opens at http://127.0.0.1:8765. On Linux the first run also adds
**TG Toys** to your application menu.

Options: `--port 8790`, `--no-browser`, `--install-desktop`, `--uninstall-desktop`.

## Sign in

1. Create an app at [my.telegram.org](https://my.telegram.org/apps), under
   *API development tools*.
2. Enter the **API ID** and **API Hash** in TG Toys.
3. Scan the QR code with Telegram (*Settings → Devices → Link Desktop Device*),
   or sign in with your phone number.

TG Toys only sees what your own account can see. Your session never leaves
your computer.

## What it does

| Page | What you get |
|---|---|
| **Search** | Users, groups, channels and bots by name or keyword, with photos and member counts |
| **User Profile** | Bio, usernames, flags, shared groups, first and last seen per group, activity by hour and a dated timeline |
| **Group History** | Messages of a channel, group or invite link, with senders, media stats, members and a daily chart |
| **Keyword Sweep** | Searches every chat you are in for keywords or a regex |
| **User Tracker** | Every message one user posted across your groups |
| **Live Monitor** | Real-time capture from chosen users, groups and channels, with optional media download |
| **Alerts** | Rules for a user, a group or every chat: any message, keywords, regex, media or indicators. Notified in the app, on the desktop, by email or by webhook |
| **Entities** | Emails, phones, URLs, IPs, crypto wallets, invite links and hashtags, extracted automatically |
| **Archive** | Everything collected, filtered and exported as CSV, JSON or an HTML report |

<p align="center"><img src="imgs/history.png" alt="Group History"></p>

### Also new in TG Toys

- **Screen-share mode.** One click (or `Shift+H`) hides your own account name,
  username, phone, ID and photo, so you can present or record the panel safely.
- **`tgtoys doctor`.** Checks Python, the packages, the data folders, your
  saved sessions, the connection to Telegram and the port.
- **Settings carry over.** If you used TGSherlock before, TG Toys imports its
  sessions, rules and data on the first start.
- **Several accounts.** Add, switch and sign out from the sidebar. Each account
  keeps its own database.

<p align="center"><img src="imgs/entities.png" alt="Entities"></p>

## Where data is stored

- `~/.config/tgtoys`: settings and sessions (mode 600)
- `~/.local/share/tgtoys`: databases and downloaded media

The web panel has no password, so keep it on localhost.

## Responsible use

TG Toys is built for defensive OSINT and threat intelligence. Investigate only
what you are authorised to. Follow local law and Telegram's Terms of Service.
Telegram is a trademark of its owner; TG Toys is not affiliated with Telegram.

## License

GPL-3.0-or-later. See [LICENSE](LICENSE), [NOTICE](NOTICE) and
[CREDITS](CREDITS.md).

## Contributors

<p>
  <a href="https://github.com/emrekybs"><img src="https://github.com/emrekybs.png" width="64" alt="emrekybs"></a>
  <a href="https://github.com/dogucyber"><img src="https://github.com/dogucyber.png" width="64" alt="dogucyber"></a>
</p>

[@emrekybs](https://github.com/emrekybs) · [@dogucyber](https://github.com/dogucyber)

---

<p align="center">
  <b>Powered by OSINT Community</b><br>
  <code>#OSINTforGood</code><br><br>
  <img src="imgs/osint-community.jpg" width="220" alt="OSINT Community"><br><br>
  <a href="https://www.linkedin.com/company/osintcommunity">LinkedIn</a> ·
  <a href="https://osint.community/">osint.community</a>
</p>
