# O-SAVS Privacy Policy

*Last Updated: December 11, 2026*

O-SAVS ("the bot") is committed to protecting user privacy and maintaining transparency regarding data collection, storage, and usage.

## 1. Information We Collect
To provide global age-verification functionality, O-SAVS stores the following minimal data in its database:
- **Discord User ID:** Stored as text to uniquely identify users across participating servers.
- **VRChat User ID:** Stored as text to map verified status between Discord and VRChat accounts.
- **Server Settings:** Guild IDs, role IDs, channel IDs (verification panel and logs), required pre-role IDs, default server language preferences, and custom verification prefix codes configured by server administrators.
- **Global User Sanction Records:** Discord User IDs or VRChat User IDs, internal reason codes, timestamps, and moderator IDs for globally banned accounts to enforce system-wide exclusions. Reasons are stored encrypted.
- **Global Server Sanction Records:** Server IDs, internal reason codes, timestamps, and moderator IDs for globally banned servers, used to ensure the bot leaves and does not rejoin those servers. Reasons are stored encrypted.
- **Admin Action Logs:** Timestamps, the acting administrator's dashboard username, the action taken, the target Discord/VRChat ID or server ID, any reason provided (stored encrypted), and a summary of the action's result (which may include details such as a server name or VRChat username), recorded for every action performed through the Admin Dashboard. Successful dashboard logins and logouts are not logged; failed login attempts are, to detect and limit abuse.

### Information Viewed by O-SAVS Administration
- **Server Metadata:** Server names and member counts are retrieved live from Discord and shown to O-SAVS Administration in the Admin Dashboard for auditing and support. They are not stored in the bot database, though they may appear in Admin Action Logs as described above.
- **Verification Logs:** When a user verifies, is linked, unlinked, or banned, a log entry is posted in the `#verification-logs` channel of each affected server, visible to that server's administrators. A global log is also posted in the primary O-SAVS server. These entries include the user's Discord ID, VRChat User ID, and VRChat display name, and the global log also names the origin server.

### Ban Evidence
When a global ban of a user or server is being reviewed or issued, O-SAVS Administration may store evidence related to that ban, such as message content along with the associated message, author, channel, and server IDs and timestamps. A ban reason is also posted there when the ban is issued, before it is stored encrypted in the database. This evidence is kept in a restricted evidence forum on Discord, hosted by Discord and accessible only to authorized O-SAVS Administration. This applies only to content relevant to the ban (see Section 2). Group owners or their representatives may request information about a specific ban, and with a valid reason, the evidence O-SAVS Administration relied on will be shown to them, as described in the [Terms of Service](TERMS.md). Outside of such a request, evidence remains accessible only to authorized O-SAVS Administration.

## 2. Information We DO NOT Collect
- **Personal Identification Documents:** We do not request, collect, or store real names, IDs, passports, driver's licenses, or facial images.
- **Message Content (with one exception):** We do not read, log, or store chat messages in any Discord server as part of normal operation. The only exception is Ban Evidence: if a message or its content relates to a global user ban or global server ban, that specific content may be stored as described in Section 1. We do not store messages unrelated to a ban.
- **VRChat Account Credentials:** O-SAVS never requests, accesses, or stores user VRChat account credentials, passwords, or login tokens. Verification relies strictly on publicly accessible profile details linked via your VRChat User ID.

## 3. How We Use Data
Collected data is used solely to:
- Verify that a Discord account is linked to a VRChat profile containing a valid verification code (in the bio) and official VRChat 18+ verification status.
- Render localized UI components, modals, buttons, and notices in the user's or server's preferred language.
- Automatically assign verified 18+ roles across mutual Discord servers operating O-SAVS.
- Maintain global user and server ban lists and audit administrative actions (linking, unlinking, banning, unbanning, ban lookups, server bans, server audits, and temporary support invites) performed through the official O-SAVS Admin Dashboard to protect participating communities from unauthorized or unsafe access.
- Review, justify, and document global bans, including handling appeals and keeping a record of past cases, using Ban Evidence where it exists.
- Perform system health audits, verify server setup permissions, and enable authorized bot administration through the restricted, credentialed O-SAVS Admin Dashboard.

## 4. Data Retention & Deletion
- **User Unlinking:** If a user is unlinked, their record is permanently deleted from the active verification database.
- **Self-Service Deletion:** Anyone can run the `/data-deletion` command at any time to delete their own linked account data. After a confirmation, it permanently deletes their verification record and removes their verified role from every server they share with the bot. Servers with a verification log channel receive a short entry showing the user's Discord ID and that they requested deletion (no VRChat ID or name). They can verify again afterwards.
- **Data Removal Requests:** Users may also request complete removal of their linked account data by opening a ticket in the [Noodle's Nexus](https://discord.gg/PeXzxBeUcB) support server.
- **Moderation & Sanction Exception:** Global user and server sanction records (IDs, reason codes, timestamps, and moderator IDs), related Admin Action Logs, and any Ban Evidence attached to them are retained indefinitely to enforce system-wide security, prevent ban evasion, keep an accurate record of administrative decisions, and protect participating communities. Data removal requests, including `/data-deletion`, will not erase global sanction records or the Ban Evidence supporting them.
- **Lifted or Overturned Bans:** If a global ban is lifted or overturned on appeal, the related sanction record and Ban Evidence are still kept as a historical record of the case.
- **Server Removal:** When O-SAVS leaves a server, server configuration settings (including language preferences and channel mappings) are purged. Global server sanction records are not purged when the bot leaves a banned server, so that the ban continues to be enforced.

## 5. Third-Party Services
O-SAVS interacts directly with:
- **Discord API:** Subject to Discord's Terms of Service and Privacy Policy.
- **VRChat API:** Subject to VRChat's Terms of Service and Privacy Policy.
