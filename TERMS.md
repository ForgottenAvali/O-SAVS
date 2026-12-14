# O-SAVS Terms of Service

*Last Updated: December 13, 2026*

By inviting, configuring, or using O-SAVS ("the bot") in your Discord server, or by verifying through the bot as an end-user, you agree to the following terms:

## 1. Acceptable Use
- **Age Requirement:** O-SAVS is designed to restrict access to adult (18+) spaces. Users under the age of 18 are strictly prohibited from attempting to bypass verification systems.
- **Account Ownership:** Users must only link Discord accounts and VRChat accounts that belong to them. Using another individual's VRChat profile or public bio to gain access to 18+ spaces may result in a global ban.
- **Safety & Conduct Standards:** Accounts found engaging in illegal activity, severe misconduct, or actions that violate Discord's Community Guidelines or VRChat's Terms of Service may be globally banned from using O-SAVS at the sole discretion of the O-SAVS Administration.
- **No Exploitation:** Server administrators and users may not attempt to reverse-engineer, exploit, or abuse the bot's API integration, language picker, or global database.
  - Users also may not attempt to link multiple Discord accounts to a single VRChat profile or use alternate accounts to bypass an existing global ban.

## 2. Server Administrator Responsibilities & Bot Access
- **Role Hierarchy & Setup Permissions:** Server owners are responsible for ensuring O-SAVS has the required permissions (`Manage Roles`, `Manage Channels`, `Send Messages`, `Embed Links`, `Read Message History`, `View Channels`) and that the bot's highest role is positioned above any verified roles.
- **Language & Server Configuration:** Administrators are responsible for configuring default server languages and ensuring panel setups comply with community needs.
- **Global Protection Settings:** During `/setup`, administrators choose whether their server applies the global ban list and the global verification sync. Both are on by default. Administrators who turn the ban list off accept that globally banned users can verify and receive the verified role in their server, and are responsible for that choice.
- **Access Management:** Server administrators must comply with Discord's Community Guidelines regarding age-gated channels and content moderation.
- **System Administration & Support Access:** The O-SAVS administrators reserve the right to audit server installations and generate temporary, single-use access links through the official O-SAVS Admin Dashboard, exclusively for technical support, verification abuse investigations, security auditing, or compliance checks.

## 3. Global Banning & System Exclusions

### 3.1 Global User Bans
- **Scope:** Global bans issued by O-SAVS administrators remove the verified role and block users from getting it in every participating Discord server that applies the global ban list, which is the default. Servers that turn the list off are not affected: banned users can still verify there, and the server's verification log shows a caution. A global ban does not remove anyone from a Discord server. Server-level administrators can choose whether their server applies the list, but cannot lift or change a ban.

### 3.2 Global Server Bans
- **Grounds:** O-SAVS Administration may globally ban a server for violating these Terms, abusing or attempting to exploit the bot, hosting or enabling verification abuse or ban evasion, or operating in violation of Discord's Community Guidelines or Terms of Service. Bans are issued at the sole discretion of O-SAVS Administration.
- **Effect:** When a server is globally banned, the bot automatically leaves it and will leave again if re-added. Server-level administrators cannot override a global server ban. Banned servers lose access to O-SAVS verification and syncing.
- **Records:** The server's ID, reason, timestamp, and moderator ID are retained to enforce the ban, as described in the [Privacy Policy](PRIVACY.md).

### 3.3 Evidence
By using the bot or having it in your server, you acknowledge that message content related to a global user ban or global server ban may be stored by O-SAVS Administration as evidence, as described in the [Privacy Policy](PRIVACY.md). O-SAVS does not read, log, or store chat messages unrelated to a ban.

### 3.4 Appeals
Users and servers who believe a global ban was issued in error may file an appeal by joining the [Noodle's Nexus](https://discord.gg/PeXzxBeUcB) support server. Decisions made by O-SAVS Administration regarding global bans are final.

### 3.5 Ban Information Requests
A caution in a verification log does not include the reason for a ban. Group owners or their representatives who wish to request information about a specific user's or server's global ban may do so through the [Noodle's Nexus](https://discord.gg/PeXzxBeUcB) support server by providing a valid reason for the request. If the request is approved, O-SAVS Administration will show the evidence it relied on for that ban. Information about other people that is not relevant to the ban may be removed.

## 4. Service Availability & Modification
O-SAVS is provided on an **"AS IS"** and **"AS AVAILABLE"** basis without warranties of any kind. The developer and/or administrators reserve the right to modify, suspend, or terminate bot operations, or revoke access to specific users/servers violating these terms, at any time without prior notice.

## 5. License & Commercial Use
O-SAVS is licensed under the **PolyForm Noncommercial License 1.0.0**. Commercial hosting, selling access to verification, or monetizing the bot's features is strictly prohibited.

## 6. Contact & Support
You can delete your own data at any time with the `/data-deletion` command. For support, bug reporting, or other data requests, join the official support server or create an issue on GitHub:
- **Noodle's Nexus:** https://discord.gg/PeXzxBeUcB
- **GitHub Repository:** https://github.com/ForgottenAvali/O-SAVS
