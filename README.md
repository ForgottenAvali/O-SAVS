<div align="center">
  <img src="https://github.com/ForgottenAvali/O-SAVS_Assets/blob/main/Banners/OSAVSBanner.png?raw=true" alt="O-SAVS Banner" width="100%" />

  <br />
  <br />

  [![Invite Bot](https://img.shields.io/badge/Invite-O--SAVS-24292F?style=for-the-badge&logo=discord&logoColor=white)](https://discord.com/oauth2/authorize?client_id=1516450694109073439)
  [![Discord](https://img.shields.io/badge/Join-Noodle's%20Nexus-5865F2?style=for-the-badge&logo=discord&logoColor=white)](https://discord.gg/PeXzxBeUcB)
  [![Ko-fi](https://img.shields.io/badge/Ko--fi-Support%20Me-F16061?style=for-the-badge&logo=ko-fi&logoColor=white)](https://ko-fi.com/forgottenavali)

  ![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)
  ![discord.py](https://img.shields.io/pypi/v/discord.py?style=flat-square&label=discord.py&color=5865F2)
  ![vrchatapi](https://img.shields.io/pypi/v/vrchatapi?style=flat-square&label=vrchatapi&color=1F9D8B)
</div>

<br />

<div align="center">

O-SAVS (Open-Source Age Verification System) is a global Discord age-verification bot designed to integrate seamlessly with VRChat profiles. It allows server administrators to restrict adult spaces by ensuring members have verified their 18+ status on VRChat. Once a user is verified in one server running O-SAVS, their status syncs across mutual servers operating the bot, subject to each server's [setup choices](#server-setup).

**Quick Links**<br />
[Features](#features) · [Admin Dashboard](#admin-dashboard) · [Maintenance Mode](#maintenance-mode) · [Self-Hosted Administration](#self-hosted-administration) · [Database](#database-architecture) · [Installation](#installation--host-setup) · [Team](#community--team) · [Legal](#legal--policies)

</div>

---

## Table of Contents

1. [How It Works](#how-it-works)
2. [Features](#features)
3. [Data Deletion](#data-deletion)
4. [Server Setup](#server-setup)
5. [Admin Dashboard](#admin-dashboard)
6. [Maintenance Mode](#maintenance-mode)
7. [Self-Hosted Administration](#self-hosted-administration)
8. [Database Architecture](#database-architecture)
9. [Installation & Host Setup](#installation--host-setup)
10. [Project Structure](#project-structure)
11. [Community & Team](#community--team)
12. [Legal & Policies](#legal--policies)

---

## How It Works

1. **Request.** A member selects **Age Verify** on a server's verification panel. Members who are already verified get the role straight away. Everyone else submits their VRChat account profile link or raw User ID (`usr_...`). The bot issues a unique verification code.
2. **Placement.** The member places the generated verification code in their VRChat bio.
3. **Confirmation.** The member clicks **I've updated my profile**. The bot checks the member's VRChat public profile to confirm account ownership and verifies that the account holds official VRChat 18+ age verification status.
4. **Assignment & Sync.** Upon verification, the verified role is assigned in the current server and automatically synced across mutual servers running O-SAVS that have global verification sync on.
5. **Localization.** Users can press **Change Language** on the verification panel and pick from any of the 40 supported languages. The whole flow (instructions, buttons, prompts, and messages) is then shown in that language. Each server also has a configurable default language.

---

## Features

- **Global Verification Sync.** Verify once and be synced automatically across participating Discord servers. Servers can turn this off, in which case verified members press **Age Verify** to get the role, without entering their VRChat ID again.
- **VRChat Profile Integration.** Generates custom verification codes for users to place in their VRChat bio to prove account ownership.
- **40 Languages.** The verification panel, prompts, notices, and the setup wizard are fully localized. Users can switch language per session, and servers set their own default.
- **Interactive Setup Wizard.** The `/setup` slash command creates a private `#verification-logs` channel and walks admins through configuration. See [Server Setup](#server-setup).
- **Self-Service Data Deletion.** Anyone can run `/data-deletion` to delete their own verification record. After a confirmation that warns them, it removes their verified role from every server they share with the bot. See [Data Deletion](#data-deletion).
- **Required Pre-Role (Optional).** Servers can require members to hold a specific role before they can verify. The verified role is granted automatically once a verified member acquires the required role.
- **Role Hierarchy Safety.** Built-in checks prevent configuration failures when managing role assignments.
- **Auto-Syncing.** Verified roles are assigned automatically to members who join, to members already in the global database when a server is set up, and to verified members when the bot starts. This applies to servers with global verification sync on. Servers with the global ban list on skip banned users.
- **Panel Updates.** On startup and after every maintenance exit, verification panels are checked and refreshed automatically if their layout has changed.
- **Maintenance Mode.** Pauses new verifications without taking the bot offline. See [Maintenance Mode](#maintenance-mode).
- **Global Bans.** Discord and VRChat IDs can be banned globally, and entire servers can be banned. Each server can choose whether to apply the user ban list. With it off, banned users can verify there and the verification log shows a caution. Banned servers are left immediately, and the bot leaves again if re-added. The primary server can never be banned. When an evidence forum is configured, each global user ban and server ban also opens an evidence thread, and unbanning posts a note in that same thread. Ban reasons are stored encrypted in the database (see [Database Architecture](#database-architecture)).
- **Auto-Cleanup.** Purges a server's configuration from the O-SAVS database upon bot removal. Discord roles, channels, and member verifications are left intact.
- **Single-Instance Lock.** Prevents two copies of the bot from running on the same host at once.
- **Admin Dashboard.** A standalone desktop application used by O-SAVS Administration to manage the bot. See [Admin Dashboard](#admin-dashboard).
- **Self-Hosted Admin Commands.** Slash-command administration for self-hosters, restricted to a configurable list of user IDs. See [Self-Hosted Administration](#self-hosted-administration).

---

## Data Deletion

Anyone can run `/data-deletion`, in a server or in a direct message with the bot, to delete their own data. The command first shows a confirmation that explains what will happen, including the servers where they currently hold the verified role, and nothing changes until they press **Delete my data**. The confirmation expires after two minutes.

On confirmation the bot deletes the user's verification record and removes the verified role in every server they share with it. If a server's verification log channel is configured, it receives a short entry showing the user's Discord ID (never their VRChat ID or name) and whether the role was removed. If the bot can't remove the role in some server, the user is told which one so they can ask that server's staff.

Records of global bans are kept and are not affected by this command, as described in the [Privacy Policy](PRIVACY.md). The command is unavailable during [Maintenance Mode](#maintenance-mode).

---

## Server Setup

Server administrators run `/setup` (requires the **Administrator** permission). The bot creates or reuses a `#verification-logs` channel locked to admins and the bot, then posts an interactive setup wizard there. Only the person who ran the command can use it.

1. **Default Server Language** (optional). Language used on the panel by default.
2. **Verified Role** (required). The role granted to verified members. It must sit below the bot's top role.
3. **Required Pre-Verification Role** (optional). A role members must hold before they can verify.
4. **Verification Panel Channel** (required). Where the panel is posted.
5. **Code Prefix** (optional). Prefix for generated codes, defaulting to `AVS-`.
6. **Global Ban List** (on by default). When on, globally banned users can't get the verified role in the server.
7. **Global Verification Sync** (on by default). When on, already verified members get the role automatically. When off, they press **Age Verify** to get it.

Steps 6 and 7 each have a **What's this?** button that explains them in the selected language. Running `/setup` again keeps the saved choices for both.

When you press **Complete Setup**, the settings are saved, and the verification panel is posted. With global verification sync on, members already in the global database are given the verified role. With the global ban list on, banned users are skipped and the role is removed from any who already hold it.

---

## Admin Dashboard

O-SAVS Administration manages the bot through a standalone desktop application rather than in-server commands. It communicates with the bot over an authenticated internal HTTP API.

> **Self-hosting?** The O-SAVS dashboard app is not included in any download. The [Dashboard package](#choose-your-download) provides the API only, so you have to build your own dashboard app. The features below describe the one used by O-SAVS Administration.

- **Account Management.** Link and unlink Discord–VRChat accounts, and globally ban or unban Discord and VRChat IDs. A dedicated list view separates linked users from banned users.
- **Server Management.** View every server the bot is in, ban or unban entire servers, and request temporary, single-use support invites for auditing purposes. Invites are sent to the administrator by direct message, so the dashboard account must be linked to a Discord ID.
- **Server Removal.** Remove the bot from a server on demand. This action requires the administrator's personal authorization code and a stated reason. The Leave Server button is greyed out for the primary server, which is labelled "(Primary)" in the list, and the bot refuses to leave or ban it from any entry point (the dashboard or the `/admin` commands).
- **Maintenance Control.** Enter or exit [Maintenance Mode](#maintenance-mode) from the sidebar. This action requires the administrator's personal authorization code.
- **Audit Logging.** Every administrative action taken through the dashboard is recorded and searchable. Reasons in the log are stored encrypted. Successful logins and logouts are not logged; failed login attempts are. Only accounts listed in `LOG_VIEWERS` in `settings.py` can view the logs: the Logs tab is hidden for everyone else, and the API refuses to return logs to any other account.
- **Restricted Access.** Access is limited to authorized administrators through a credentialed login. Accounts linked to a Discord ID are cross-checked against the admin allow-list (`utils/administrator_user_ids.json`). Failed login attempts are rate-limited (5 attempts, then a 15-minute lockout), as are failed authorization codes.
- **Session Security.** Sessions use bearer tokens that expire after 7 days. Logging out, or resetting an account's password or authorization code, or disabling the account, ends its sessions. Saved sessions are stored in the operating system's secure credential store.
- **Updates.** The application checks for new releases and displays release notes for each version.

> **Authorization codes** are 12-character codes assigned per account and are required for the most sensitive actions: removing the bot from a server and toggling maintenance mode. Create dashboard accounts, reset passwords and authorization codes, and disable or re-enable accounts with `create_admin.py`.

---

## Maintenance Mode

Maintenance Mode allows administrators to work on the bot remotely without shutting it down. Global verification data, bans, and links remain fully intact while it is active.

- **Entering.** The bot's presence changes to offline (invisible). The bot process, API, and database remain running.
- **While Active.** Selecting **Age Verify** displays an "Under Maintenance" notice instead of the verification form. Members who were already mid-verification are also stopped at submission.
- **Exiting.** The VRChat module (`data/vrchat.py`), the language files and the verification cog are reloaded without restarting the bot, so updated code is applied immediately. The bot's VRChat session is kept, so it does not log in again. The admin allow-list is reloaded as well. Verification panels are then checked and refreshed if they changed, and the bot's status returns to normal.
- **Failure Handling.** If the VRChat module, language files or verification cog fail to reload (for example, because of a code error), maintenance mode remains active and the error is reported. The bot never returns to service on broken code. If only the admin list fails to reload, the previous list is kept and a warning is shown.
- **Persistence.** The maintenance state is stored in the database and survives a bot restart.

Maintenance Mode can be toggled in two ways:

- **Admin Dashboard.** Available to O-SAVS Administration and protected by the administrator's personal authorization code.
- **`/admin maintenance`.** Available on self-hosted installations and restricted to the user IDs in `administrator_user_ids.json`.

---

## Self-Hosted Administration

The bot loads **one** administration cog at startup, in the following order of priority:

1. **`cogs/admin_api.py`** enables the authenticated HTTP API used by the Admin Dashboard.
2. **`cogs/admin_commands.py`** enables `/admin` slash commands, restricted to the user IDs in the admin allow-list.
3. **Neither present.** The bot runs normally without administration tools.

> Each [download](#choose-your-download) includes only the files for its own administration option. `admin_core.py` is in all three. For no administration tools at all, use the NoAdmin package: it can't link or unlink accounts, manage global bans or server bans, or toggle Maintenance Mode.

### Admin Allow-List

Administrators are listed by Discord user ID in `utils/administrator_user_ids.json`:

```json
{
  "allowed_user_ids": [123456789012345678]
}
```

The file is re-read whenever it changes, and again every time maintenance mode is exited, so edits (including removing an administrator) take effect immediately without restarting the bot.

### Slash Commands

Commands are registered under `/admin` in the server set as `PRIMARY_SERVER`, and may only be used by the user IDs in the allow-list above.

- `/admin link <user> <vrchat_id> [reason]` globally links a Discord user to a VRChat account.
- `/admin unlink <user> [reason]` globally unlinks a Discord user.
- `/admin ban <target> <reason>` globally bans a Discord ID or VRChat ID, and removes the verified role from the user in every server that applies the ban list. The verification record is kept.
- `/admin unban <target> <reason>` removes a global ban.
- `/admin bancheck <target>` checks whether a Discord ID or VRChat ID is banned.
- `/admin servers` lists the servers the bot is in.
- `/admin invite <server_id>` sends you a one-hour, single-use invite to a server by direct message.
- `/admin leave <server_id> <reason>` removes the bot from a server. Refused for the primary server.
- `/admin serverban <server_id> <reason>` bans a server and leaves it. Refused for the primary server.
- `/admin serverunban <server_id> <reason>` unbans a server.
- `/admin maintenance <on|off>` enables or disables [Maintenance Mode](#maintenance-mode).

> Access to these commands is controlled solely by the admin allow-list. Keep it limited to people you fully trust.

---

## Database Architecture

### Bot Database

Stored in `utils/database.db` (SQLite, WAL mode).

- **`server_settings`** stores per-guild configuration. Primary key: `server_id`. Fields: `verified_role`, `verify_channel`, `verification_logs`, `av_start_code`, `required_role`, `language`, `global_bans`, `global_sync`.
- **`verified_users`** maps Discord accounts to VRChat accounts. Primary key: `discord_id`. Fields: `vrchat_id` (unique, stored lowercase).
- **`banned_users`** holds global user ban records. Primary key: `target_id`, which may be either a Discord ID or a VRChat User ID. Fields: `reason` (stored encrypted), `moderator_id`, `timestamp`, `ban_group`, `evidence_thread_id`. Bans issued together (a Discord ID and its linked VRChat ID) share a `ban_group`, so lifting one lifts the other.
- **`banned_servers`** holds banned server records. The bot automatically leaves any server listed here. Primary key: `server_id`. Fields: `reason` (stored encrypted), `moderator_id`, `timestamp`, `evidence_thread_id`.
- **`bot_state`** stores persistent runtime state, such as the maintenance mode flag. Primary key: `key`. Fields: `value`.

### Admin Database

Stored in `utils/admin_app.db`. Used only when the Admin Dashboard API (`admin_api.py`) is installed.

- **`admin_accounts`** stores dashboard administrator credentials. Passwords and authorization codes are stored as salted hashes. Primary key: `username`. Fields: `password_hash`, `salt`, `discord_id`, `auth_code_hash`, `auth_code_salt`, plus the hashing cost, a session counter and a disabled flag.
- **`action_log`** is the audit trail of administrative actions. Primary key: `id`. Fields: `timestamp`, `actor_username`, `action`, `target`, `reason` (stored encrypted), `result_summary`.

### Ban Reason Encryption

Ban reasons in `banned_users`, `banned_servers` and `action_log` are encrypted before they are written, so a leaked database file alone does not reveal them. The plaintext reason is still posted to Discord (the evidence thread and log embeds) before it is encrypted, and administrators see it decrypted in the dashboard and `/admin bancheck`. Encryption uses the standard library only (HMAC-SHA256 in counter mode with an HMAC integrity tag) and a key from `BAN_REASON_KEY` in `.env`, which is never stored in the database. Rows created before encryption was added are encrypted automatically on first start. **If the key is lost, stored reasons cannot be recovered**, so keep a backup away from the database.

---

## Installation & Host Setup

### Choose Your Download

Each release has three install packages. Download **one** of them from the release's **Assets** list.

| Package | Administration | Admin files in `cogs/` |
| --- | --- | --- |
| `O-SAVS-<version>-Commands.zip` | `/admin` slash commands in Discord. Recommended for self-hosters. | `admin_core.py`, `admin_commands.py` |
| `O-SAVS-<version>-Dashboard.zip` | The HTTP API for an admin dashboard. **The dashboard app is not included.** | `admin_core.py`, `admin_api.py`, `admin_app_db.py`, `admin_update.py`, `create_admin.py` |
| `O-SAVS-<version>-NoAdmin.zip` | None. No admin commands or API. | `admin_core.py` |

> **No dashboard app is included.** The Dashboard package only provides the bot-side API. You have to build the dashboard app yourself to use it. If you don't plan to, download the Commands or NoAdmin package.

Verification and `/setup` work the same in all three. GitHub's automatic **Source code** archives are not install packages.

> **Switching packages?** Delete the old package's admin files from `cogs/` first, because unzipping over an install doesn't remove them. A leftover `admin_api.py` also takes priority over the `/admin` commands. Before moving to NoAdmin, turn [Maintenance Mode](#maintenance-mode) off, since it stays on across restarts and NoAdmin has no way to disable it.

### Prerequisites & Permissions

- **Python** 3.10 or higher.
- **Discord Application** with a bot token and the **Server Members Intent** enabled in the [Discord Developer Portal](https://discord.com/developers/applications).
- **Bot Permissions** in each server the bot is added to:
  - **Manage Roles** (`manage_roles`): Required to assign and remove verified roles across members.
  - **Manage Channels** (`manage_channels`): Required during `/setup` to create and configure the `#verification-logs` channel with strict overrides.
  - **Send Messages & View Channels**: Required to send panels, interact with users, and post logs.
  - **Embed Links & Attach Files**: Required to render styled UI layouts and status notices.
  - **Create Invite** (optional): Only needed for the admin invite command and dashboard feature.
- **VRChat Account** that the bot uses to read public profiles. A dedicated account is recommended.
- **Windows Python launcher (`py`)** if you use `run.bat`. It is included with the standard Python installer from python.org.

> **Role Hierarchy Safety:** The bot's top role in your Discord server must be positioned **higher** than the verified role and required pre-roles it is configured to manage.

### 1. Install Dependencies

`requirements.txt` lives in the top-level `O-SAVS` folder, one folder above the `AVS` folder that holds `run.bat` and `bot.py`.

**Windows:** you can skip this step. `run.bat` installs and updates the dependencies for you every time it starts (see [Step 5](#5-start-the-bot)).

**Manual install (Linux, macOS, or Windows without `run.bat`):** run this from the `O-SAVS` folder (the one that contains `requirements.txt`):

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Create a `.env` file in the top-level `O-SAVS` folder, next to `requirements.txt` (one folder above `bot.py`).

Required:

- `BOT_TOKEN`: Discord bot token.
- `VRC_USER`: VRChat account username.
- `VRC_PASS`: VRChat account password.
- `CONTACT`: Contact information included in the user agent sent to the VRChat API.
- `BAN_REASON_KEY`: Secret used to encrypt ban reasons (32+ random characters). Generate one with `python -c "import secrets; print(secrets.token_urlsafe(48))"`. Keep it private and backed up; losing it makes stored reasons unreadable.

Dashboard package only:

- `ADMIN_API_HOST`: Address the admin API listens on.
- `ADMIN_API_PORT`: Port the admin API listens on.
- `GITHUB_TOKEN`: Token used to check for and download dashboard updates.
- `GITHUB_REPO`: Repository the dashboard updates are published to.

### 3. Configure `settings.py`

- `PRIMARY_SERVER`: ID of your main server. The `/admin` commands are registered here, it is excluded from the public server count, and the bot can never leave or ban it.
- `LOG_VIEWERS`: Dashboard usernames allowed to view the audit logs, in lowercase (matching ignores the capitalisation of the account's username). Only needed when the Admin Dashboard API is installed. Accounts not listed here don't see the Logs tab and are refused by the API.
- `GLOBAL_LOG_CHANNEL_ID`: ID of the channel in the primary server where global verification events are logged.
- `EVIDENCE_FORUM_CHANNEL_ID`: ID of a forum channel where an evidence thread is created for each global user ban and server ban. Leave unset to disable evidence threads.
- `BOT_ID`: The bot's own user ID. It is excluded from the verified-user count.

### 4. Configure the Admin Allow-List

Skip this step for the NoAdmin package. Otherwise, add the Discord user IDs of your administrators to `utils/administrator_user_ids.json`. See [Admin Allow-List](#admin-allow-list).

### 5. Start the Bot

**Windows (recommended):** double-click `run.bat`.

`run.bat` does the following:

1. Switches to its own folder, so it works no matter where you launch it from.
2. Looks for `requirements.txt` in the parent folder and runs `pip install -U -r` on it. If the file is missing, it skips the install and continues. If the install fails, it shows the error and stops.
3. Starts `bot.py` and passes along any arguments you gave it.
4. Pauses when the bot exits so you can read any errors.

**Manual start (Linux, macOS, or Windows without `run.bat`):** run this from the `AVS` folder (the one that contains `bot.py`):

```bash
python bot.py
```

On first launch, VRChat may request a two-factor code in the console. Once entered, the session token is saved to `utils/vrc_auth_token.json` and reused on later launches. The bot creates its database automatically, so make sure the `utils` folder exists.

---

## Project Structure

```
O-SAVS/
  .env                      Environment variables (see Installation & Host Setup)
  requirements.txt          Python dependencies
  AVS/
    run.bat                 Windows launcher: installs requirements, starts bot.py
    bot.py                  Entry point, status loop, startup
    settings.py             Server and channel IDs, dashboard log access
    cogs/
      verification.py       Verification flow, panels, /setup wizard
      admin_core.py         Shared admin logic (required by both admin options)
      admin_api.py          Dashboard HTTP API (Dashboard package)
      admin_app_db.py       Dashboard accounts and audit log (Dashboard package)
      admin_update.py       Dashboard update checks (Dashboard package)
      admin_commands.py     /admin slash commands (Commands package)
      create_admin.py       Create dashboard accounts, set authorization codes (Dashboard package)
    data/
      database.py           Bot database access and ban reason encryption
      languages.py          All localized text
      vrchat.py             VRChat API login and profile lookups
      sanitize.py           ID parsing and markdown escaping for admin input and names
      lock.py               Single-instance lock
    utils/
      database.db           Bot database (created automatically)
      admin_app.db          Dashboard accounts and audit log (created automatically)
      administrator_user_ids.json  Admin allow-list
      vrc_auth_token.json   Saved VRChat session (created automatically)
      panel_state.json      Panel layout hash (created automatically)
```

---

## Community & Team

- [Meet the O-SAVS Team](TEAM.md): contact info and roles for development, administration, and support staff.
- [O-SAVS Partners](PARTNERS.md): affiliated communities, VRChat groups, and partner organizations.

---

## Legal & Policies

- [Privacy Policy](PRIVACY.md): details on data collection, storage, and retention.
- [Terms of Service](TERMS.md): usage rules, server admin responsibilities, and guidelines.
- [License](LICENSE.md): PolyForm Noncommercial License 1.0.0.

You are free to use, modify, and host this bot for non-commercial community use. Commercial hosting, selling, or monetization of this software is strictly prohibited.

The bot is hosted 24/7 by ForgottenAvali and can be added to your server for free in [Noodle's Nexus](https://discord.gg/PeXzxBeUcB) or through the `INVITE O-SAVS` button above.

---

<div align="center">
  <sub>O-SAVS · Maintained by <a href="https://ko-fi.com/forgottenavali">ForgottenAvali</a> · Licensed under PolyForm Noncommercial 1.0.0</sub>
</div>
