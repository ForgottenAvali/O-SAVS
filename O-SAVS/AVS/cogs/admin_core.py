import asyncio, importlib, logging, discord, os, json, secrets

from typing import Optional
from discord.ext import commands

from cogs.verification import send_log
import data.languages as data_languages
import data.vrchat as data_vrchat
from data.database import (
    get_verified_users_page,
    get_verified_users_after,
    get_discord_id_from_vrchat,
    add_verified_user,
    remove_verified_user,
    get_vrchat_id_from_discord,
    get_server_settings,
    is_banned,
    add_banned_user,
    remove_banned_user_and_group,
    get_banned_user,
    set_ban_thread_id,
    get_ban_thread_id,
    set_server_ban_thread_id,
    get_server_ban_thread_id,
    get_all_banned_users,
    is_server_banned,
    add_banned_server,
    remove_banned_server,
    get_all_banned_servers,
    get_maintenance_mode,
    set_maintenance_mode,
)
from data.sanitize import escape_link_text, looks_like_discord_id, parse_vrchat_id
from settings import EVIDENCE_FORUM_CHANNEL_ID, PRIMARY_SERVER

VERIFICATION_EXTENSION = "cogs.verification"
ADMIN_USERS = os.path.join(os.path.dirname(__file__), "..", "utils", "administrator_user_ids.json")

_allowed_ids: set[str] = set()
_admin_ids_mtime: Optional[int] = None


def reload_admin_ids() -> Optional[str]:
    global _allowed_ids, _admin_ids_mtime
    try:
        _admin_ids_mtime = os.stat(ADMIN_USERS).st_mtime_ns
    except OSError:
        pass
    try:
        with open(ADMIN_USERS, "r", encoding="utf-8") as f:
            data = json.load(f)
        _allowed_ids = {str(uid) for uid in data.get("allowed_user_ids", [])}
    except (FileNotFoundError, json.JSONDecodeError, OSError, AttributeError) as e:
        logging.error(f"[AdminCore] Error reading {ADMIN_USERS}: {e}")
        return f"{type(e).__name__}: {e}"
    return None

def _reload_if_changed() -> None:
    try:
        mtime = os.stat(ADMIN_USERS).st_mtime_ns
    except OSError:
        return
    if mtime != _admin_ids_mtime:
        reload_admin_ids()

def is_user_allowed(user_id) -> bool:
    _reload_if_changed()
    return str(user_id) in _allowed_ids

reload_admin_ids()

async def resolve_target(target_input: str) -> tuple[Optional[int], Optional[str]]:
    target_input = target_input.strip()

    if looks_like_discord_id(target_input):
        discord_id = int(target_input)
        vrchat_id = await get_vrchat_id_from_discord(discord_id)
        return discord_id, vrchat_id

    vrchat_id = parse_vrchat_id(target_input)
    if vrchat_id is None:
        return None, None

    return await get_discord_id_from_vrchat(vrchat_id), vrchat_id

async def get_or_fetch_user(bot: commands.Bot, user_id: int) -> Optional[discord.User]:
    user = bot.get_user(user_id)
    if user:
        return user
    try:
        return await bot.fetch_user(user_id)
    except (discord.NotFound, discord.HTTPException):
        return None

async def get_bot_servers(bot: commands.Bot) -> list[dict]:
    servers = []
    for guild in bot.guilds:
        try:
            settings = await get_server_settings(guild.id) or {}
        except Exception as e:
            logging.error(f"[AdminCore] Could not load settings for {guild.id}: {e}")
            settings = {}
        servers.append(
            {
                "id": guild.id,
                "name": guild.name,
                "member_count": guild.member_count,
                "is_primary": guild.id == PRIMARY_SERVER,
                "bot_name": guild.me.display_name if guild.me else bot.user.name,
                "av_start_code": settings.get("av_start_code"),
                "language": settings.get("language"),
            }
        )
    return servers

async def get_all_linked_users(limit: int = 100, offset: int = 0, after: Optional[int] = None) -> dict:
    if after is not None:
        rows, total, next_after = await get_verified_users_after(after, limit)
        return {
            "users": [{"discord_id": d_id, "vrchat_id": v_id} for d_id, v_id in rows],
            "total": total,
            "limit": limit,
            "after": after,
            "next_after": next_after,
        }

    rows, total = await get_verified_users_page(limit, offset)
    return {
        "users": [{"discord_id": d_id, "vrchat_id": v_id} for d_id, v_id in rows],
        "total": total,
        "limit": limit,
        "offset": offset,
    }

async def get_all_banned() -> list[dict]:
    return await get_all_banned_users()

async def generate_and_send_invite(bot: commands.Bot, guild_id: int, admin_discord_id: Optional[int]) -> dict:
    guild = bot.get_guild(guild_id)
    if not guild:
        return {"success": False, "error": f"Bot is not in a server with ID `{guild_id}`."}

    if not admin_discord_id:
        return {
            "success": False,
            "error": "Your dashboard account isn't linked to a Discord ID, so an invite can't be DMed to you.",
        }

    channel = next(
        (c for c in guild.text_channels if c.permissions_for(guild.me).create_instant_invite),
        None,
    )
    if not channel:
        return {"success": False, "error": f"Bot doesn't have permission to create an invite in `{guild.name}`."}

    try:
        invite = await channel.create_invite(max_uses=1, max_age=3600, reason="Admin dashboard server invite request")
    except discord.Forbidden:
        return {"success": False, "error": f"Missing permissions to create an invite in `{guild.name}`."}
    except discord.HTTPException as e:
        return {"success": False, "error": f"Discord API error creating invite: {e}"}

    user = await get_or_fetch_user(bot, admin_discord_id)
    if not user:
        return {"success": False, "error": "Could not find your Discord account to send the invite."}

    try:
        await user.send(f"Here's your invite to **{guild.name}**: {invite.url}\n(Expires in 1 hour, single use.)")
    except discord.Forbidden:
        return {"success": False, "error": "Could not DM you the invite -- check your Discord privacy settings."}

    return {"success": True, "message": f"Invite to {guild.name} sent to your Discord DMs!"}

async def perform_leave_server(bot: commands.Bot, guild_id: int) -> dict:
    if guild_id == PRIMARY_SERVER:
        return {"success": False, "error": "The primary server can't be left or banned."}
    guild = bot.get_guild(guild_id)
    if not guild:
        return {"success": False, "error": f"Bot is not in a server with ID `{guild_id}`."}

    guild_name = guild.name
    try:
        await guild.leave()
    except discord.HTTPException as e:
        return {"success": False, "error": f"Discord API error leaving server: {e}"}

    return {"success": True, "server_id": guild_id, "server_name": guild_name}

async def perform_ban_server(
    bot: commands.Bot, operator_id, server_id: int, reason: str, operator_name=None
) -> dict:
    if server_id == PRIMARY_SERVER:
        return {"success": False, "error": "The primary server can't be left or banned."}
    if await is_server_banned(server_id):
        return {"success": False, "error": f"Server `{server_id}` is already banned."}

    guild = bot.get_guild(server_id)
    server_name = guild.name if guild else None

    thread_url, thread_error = await create_server_evidence_thread(
        bot, server_id, server_name, reason, operator_id, operator_name
    )

    await add_banned_server(server_id, reason, operator_id)
    if thread_url:
        await set_server_ban_thread_id(server_id, _thread_id_from_url(thread_url))

    left = False
    if guild:
        try:
            await guild.leave()
            left = True
        except discord.HTTPException as e:
            logging.error(f"[AdminCore] Failed to leave banned server {server_id}: {e}")

    return {
        "success": True,
        "server_id": server_id,
        "server_name": server_name,
        "bot_was_in_server": guild is not None,
        "left_server": left,
        "evidence_thread": thread_url,
        "errors": [thread_error] if thread_error else [],
    }

async def perform_unban_server(
    server_id: int, bot=None, operator_id=None, operator_name=None, reason=None
) -> dict:
    thread_id = await get_server_ban_thread_id(server_id)
    if not await remove_banned_server(server_id):
        return {"success": False, "error": f"Server `{server_id}` is not currently banned."}

    errors = []
    if bot is not None and thread_id:
        err = await post_unban_note(bot, thread_id, operator_id, operator_name, reason)
        if err:
            errors.append(err)
    return {"success": True, "server_id": server_id, "errors": errors}

async def enforce_server_bans(bot: commands.Bot) -> int:
    count = 0
    for guild in list(bot.guilds):
        if await is_server_banned(guild.id):
            try:
                await guild.leave()
                count += 1
                logging.info(f"[AdminCore] Left banned server {guild.name} ({guild.id})")
            except discord.HTTPException as e:
                logging.error(f"[AdminCore] Failed to leave banned server {guild.id}: {e}")
    return count

async def send_verify_log(bot, guild, action, member, vrchat_id, operator_id, operator_name, reason=None, verified=None):
    settings = await get_server_settings(guild.id)
    log_channel_id = settings.get("verification_logs")
    if not log_channel_id:
        return

    channel = guild.get_channel(log_channel_id)
    if not channel or not isinstance(channel, discord.TextChannel):
        return

    vrc_user = await data_vrchat.get_vrchat_user(vrchat_id)
    username = vrc_user.get("username", "Unknown User") if vrc_user else "Unknown User"

    fields = []
    if member:
        fields.append(("User", f"{member.mention} (`{member.id}`)"))
    fields.append(("VRChat Account", f"[{escape_link_text(username)}](https://vrchat.com/home/user/{vrchat_id}) (`{vrchat_id}`)"))
    operator_display = f"<@{operator_id}> (`{operator_id}`)" if operator_id else f"{operator_name} (dashboard)"
    fields.append(("Operator", operator_display))
    if reason:
        fields.append(("Reason", reason))

    try:
        await send_log(channel, f"🛡️ {action}", discord.Color.red(), fields, verified)
    except (discord.Forbidden, discord.HTTPException) as e:
        logging.error(f"[AdminCore] Failed to send log in {guild.name} ({guild.id}): {e}")

async def perform_link(bot, operator_id, operator_name, target_user_id: int, vrchat_id: str, reason: Optional[str] = None) -> dict:
    vrchat_id = parse_vrchat_id(vrchat_id)
    if not vrchat_id:
        return {"success": False, "error": "That isn't a valid VRChat user ID. It should look like `usr_` followed by a UUID."}

    if await is_banned(target_user_id):
        return {"success": False, "error": f"Discord user `{target_user_id}` is globally banned. Unban them first."}
    if await is_banned(vrchat_id):
        return {"success": False, "error": f"VRChat account `{vrchat_id}` is globally banned. Unban it first."}

    vrc_user = await data_vrchat.get_vrchat_user(vrchat_id)
    if not vrc_user:
        return {"success": False, "error": f"Unable to fetch a VRChat profile for `{vrchat_id}`."}

    username = vrc_user.get("username", "Unknown User")
    if not await add_verified_user(target_user_id, vrchat_id):
        existing_vrc = await get_vrchat_id_from_discord(target_user_id)
        if existing_vrc and existing_vrc != vrchat_id:
            return {
                "success": False,
                "error": f"Discord user `{target_user_id}` is already linked to a different VRChat account (`{existing_vrc}`). Unlink them first.",
            }
        other = await get_discord_id_from_vrchat(vrchat_id)
        return {
            "success": False,
            "error": f"VRChat account `{vrchat_id}` is already linked to a different Discord user (`{other}`). Unlink it first.",
        }

    from cogs.verification import current_moment
    verified = current_moment()

    added_count = 0
    already_had_count = 0
    error_summary = []

    for guild in bot.guilds:
        member = guild.get_member(target_user_id)
        if not member:
            continue

        settings = await get_server_settings(guild.id)
        role_id = settings.get("verified_role")
        if not role_id:
            continue

        required_role_id = settings.get("required_role")
        req_role = guild.get_role(required_role_id) if required_role_id else None

        role = guild.get_role(role_id)
        if role:
            if role in member.roles:
                already_had_count += 1
            elif not req_role or req_role in member.roles:
                try:
                    await member.add_roles(
                        role, reason=f"Global Admin Link by {operator_name}" + (f": {reason}" if reason else "")
                    )
                    added_count += 1
                except discord.Forbidden:
                    error_summary.append(f"• **{guild.name}:** Missing permissions to add role")
                except discord.HTTPException as e:
                    error_summary.append(f"• **{guild.name}:** API error (`{e.status}`): `{e.text}`")

        await send_verify_log(bot, guild, "Admin Global Link", member, vrchat_id, operator_id, operator_name, reason, verified)
        await asyncio.sleep(0.5)

    return {
        "success": True,
        "vrchat_username": username,
        "vrchat_id": vrchat_id,
        "target_user_id": target_user_id,
        "added_count": added_count,
        "already_had_count": already_had_count,
        "errors": error_summary,
    }

async def perform_unlink(bot, operator_id, operator_name, target_user_id: int, reason: Optional[str] = None) -> dict:
    vrchat_id = await get_vrchat_id_from_discord(target_user_id)
    if not vrchat_id:
        return {"success": False, "error": f"No linked VRChat account found for Discord ID `{target_user_id}`."}

    vrc_user = await data_vrchat.get_vrchat_user(vrchat_id)
    username = vrc_user.get("username", "Unknown User") if vrc_user else "Unknown User"

    removed = await remove_verified_user(target_user_id)
    if not removed:
        return {"success": False, "error": f"Failed to remove database record for `{target_user_id}`."}

    removed_count = 0
    did_not_have_count = 0
    error_summary = []

    for guild in bot.guilds:
        member = guild.get_member(target_user_id)
        if not member:
            continue

        settings = await get_server_settings(guild.id)
        role_id = settings.get("verified_role")
        if not role_id:
            continue

        role = guild.get_role(role_id)
        if role:
            if role in member.roles:
                try:
                    await member.remove_roles(
                        role, reason=f"Global Admin Unlink by {operator_name}" + (f": {reason}" if reason else "")
                    )
                    removed_count += 1
                except discord.Forbidden:
                    error_summary.append(f"• **{guild.name}:** Missing permissions to remove role")
                except discord.HTTPException as e:
                    error_summary.append(f"• **{guild.name}:** API error (`{e.status}`): `{e.text}`")
            else:
                did_not_have_count += 1

        await send_verify_log(bot, guild, "Admin Global Unlink", member, vrchat_id, operator_id, operator_name, reason)
        await asyncio.sleep(0.5)

    return {
        "success": True,
        "vrchat_username": username,
        "vrchat_id": vrchat_id,
        "target_user_id": target_user_id,
        "removed_count": removed_count,
        "did_not_have_count": did_not_have_count,
        "errors": error_summary,
    }

def _thread_id_from_url(url: str) -> str:
    return url.rstrip("/").rsplit("/", 1)[-1]

async def post_unban_note(bot: commands.Bot, thread_id, operator_id, operator_name, reason) -> Optional[str]:
    try:
        thread = bot.get_channel(int(thread_id)) or await bot.fetch_channel(int(thread_id))
    except (ValueError, discord.NotFound, discord.Forbidden, discord.HTTPException) as e:
        return f"Unban note not posted: could not load the evidence thread ({e})."
    if not isinstance(thread, discord.Thread):
        return "Unban note not posted: the evidence thread is not a thread."

    unbanned_by = f"<@{operator_id}>" if operator_id else f"{operator_name} (dashboard)"
    text = (reason or "").strip() or "No reason provided"
    content = f"**Unbanned** by {unbanned_by}\nReason: {text}"[:2000]
    try:
        await thread.send(content, allowed_mentions=discord.AllowedMentions.none())
    except (discord.Forbidden, discord.HTTPException) as e:
        logging.error(f"[AdminCore] Failed to post unban note: {e}")
        return f"Unban note not posted: {e}"
    return None

def _short_reason(reason: str) -> str:
    head = reason.split(":", 1)[0].strip()
    return head or reason.strip()

async def _get_evidence_forum(bot: commands.Bot):
    if not EVIDENCE_FORUM_CHANNEL_ID:
        return None, None

    channel = bot.get_channel(EVIDENCE_FORUM_CHANNEL_ID)
    if channel is None:
        try:
            channel = await bot.fetch_channel(EVIDENCE_FORUM_CHANNEL_ID)
        except (discord.NotFound, discord.Forbidden, discord.HTTPException) as e:
            return None, f"Evidence thread not created: could not load the forum channel ({e})."

    if not isinstance(channel, discord.ForumChannel):
        return None, "Evidence thread not created: EVIDENCE_FORUM_CHANNEL_ID is not a forum channel."
    return channel, None

async def create_server_evidence_thread(
    bot: commands.Bot, server_id, server_name, reason: str, operator_id, operator_name
) -> tuple[Optional[str], Optional[str]]:
    channel, error = await _get_evidence_forum(bot)
    if channel is None:
        return None, error

    label = (server_name or "").strip() or str(server_id)
    content = f"Description: {_short_reason(reason)}\nServer: {label} | {server_id}"
    banned_by = f"<@{operator_id}>" if operator_id else f"{operator_name} (dashboard)"
    content += f"\nBanned by: {banned_by}"
    name = f"{label} (Server)"[:100]

    try:
        created = await channel.create_thread(
            name=name,
            content=content,
            allowed_mentions=discord.AllowedMentions.none(),
            reason="O-SAVS server ban evidence thread",
        )
    except (discord.Forbidden, discord.HTTPException) as e:
        logging.error(f"[AdminCore] Failed to create server evidence thread: {e}")
        return None, f"Evidence thread not created: {e}"

    return created.thread.jump_url, None

async def create_evidence_thread(
    bot: commands.Bot, discord_id, vrchat_id, reason: str, operator_id, operator_name
) -> tuple[Optional[str], Optional[str]]:
    channel, error = await _get_evidence_forum(bot)
    if channel is None:
        return None, error

    description = _short_reason(reason)

    label = ""
    vrc_link = None
    if vrchat_id:
        try:
            vrc_user = await data_vrchat.get_vrchat_user(vrchat_id)
            label = ((vrc_user or {}).get("username") or "").strip()
        except Exception:
            label = ""
        label = label or str(vrchat_id)
        vrc_link = f"[{escape_link_text(label)}](https://vrchat.com/home/user/{vrchat_id})"

    if vrchat_id and discord_id:
        kind, ids = "VRC & Discord", f"{vrc_link} | {discord_id}"
    elif vrchat_id:
        kind, ids = "VRC", vrc_link
    else:
        label, kind, ids = str(discord_id), "Discord", str(discord_id)

    content = f"Description: {description}\n{kind}: {ids}"
    banned_by = f"<@{operator_id}>" if operator_id else f"{operator_name} (dashboard)"
    content += f"\nBanned by: {banned_by}"
    name = f"{label} ({kind})"[:100]

    try:
        created = await channel.create_thread(
            name=name,
            content=content,
            allowed_mentions=discord.AllowedMentions.none(),
            reason="O-SAVS global ban evidence thread",
        )
    except (discord.Forbidden, discord.HTTPException) as e:
        logging.error(f"[AdminCore] Failed to create evidence thread: {e}")
        return None, f"Evidence thread not created: {e}"

    return created.thread.jump_url, None

async def perform_ban(
    bot, operator_id, operator_name, target_input: str, reason: str
) -> dict:
    discord_id, vrchat_id = await resolve_target(target_input)

    if not discord_id and not vrchat_id:
        return {"success": False, "error": "Target must be a Discord user ID or a VRChat user ID (`usr_...`)."}

    if vrchat_id:
        vrchat_id = vrchat_id.lower()

    ban_discord, ban_vrchat = discord_id, vrchat_id

    keys = [str(k) for k in (ban_discord, ban_vrchat) if k]
    if all([await is_banned(k) for k in keys]):
        return {"success": False, "error": f"Target `{target_input}` is already globally banned."}

    new_keys = [k for k in keys if not await is_banned(k)]
    ban_group = secrets.token_hex(8) if len(new_keys) > 1 else None
    for k in new_keys:
        await add_banned_user(target_id=k, reason=reason, moderator_id=operator_id, ban_group=ban_group)

    removed_count = 0
    did_not_have_count = 0
    error_summary = []

    if discord_id:
        await remove_verified_user(discord_id)

    if ban_discord:
        for guild in bot.guilds:
            member = guild.get_member(ban_discord)
            if not member:
                continue

            settings = await get_server_settings(guild.id)
            role_id = settings.get("verified_role")
            if not role_id:
                continue

            role = guild.get_role(role_id)
            if role:
                if role in member.roles:
                    try:
                        await member.remove_roles(role, reason="Global Ban Enforced")
                        removed_count += 1
                    except discord.Forbidden:
                        error_summary.append(f"• **{guild.name}:** Missing permissions to remove role")
                    except discord.HTTPException as e:
                        error_summary.append(f"• **{guild.name}:** API error (`{e.status}`): `{e.text}`")
                else:
                    did_not_have_count += 1

            if vrchat_id:
                await send_verify_log(
                    bot, guild, "Global User Ban", member, vrchat_id, operator_id, operator_name, "Global Ban Enforced"
                )

            await asyncio.sleep(0.5)

    thread_url, thread_error = await create_evidence_thread(
        bot, ban_discord, ban_vrchat, reason, operator_id, operator_name
    )
    if thread_error:
        error_summary.append(f"• {thread_error}")
    if thread_url:
        await set_ban_thread_id(new_keys, _thread_id_from_url(thread_url))

    return {
        "success": True,
        "discord_id": ban_discord,
        "vrchat_id": ban_vrchat,
        "removed_count": removed_count,
        "did_not_have_count": did_not_have_count,
        "evidence_thread": thread_url,
        "errors": error_summary,
    }

async def perform_unban(bot, operator_id, operator_name, target_input: str, reason: str) -> dict:
    discord_id, vrchat_id = await resolve_target(target_input)

    keys = {str(k).strip() for k in (discord_id, vrchat_id, target_input.strip().lower()) if k}

    thread_ids: list[str] = []
    for key in keys:
        tid = await get_ban_thread_id(key)
        if tid and tid not in thread_ids:
            thread_ids.append(tid)

    removed: list[str] = []
    for key in keys:
        removed.extend(await remove_banned_user_and_group(key))

    for target in removed:
        if looks_like_discord_id(target):
            discord_id = int(target)
        else:
            vrchat_id = target

    unbanned = bool(removed)

    if not unbanned:
        return {"success": False, "error": f"Target `{target_input}` is not currently globally banned."}

    errors = []
    for tid in thread_ids:
        err = await post_unban_note(bot, tid, operator_id, operator_name, reason)
        if err:
            errors.append(f"• {err}")

    return {"success": True, "discord_id": discord_id, "vrchat_id": vrchat_id, "errors": errors}

async def perform_get_ban(bot, target_input: str) -> dict:
    discord_id, vrchat_id = await resolve_target(target_input)

    ban_info = None
    for key in [discord_id, vrchat_id, target_input]:
        if key:
            ban_info = await get_banned_user(key)
            if ban_info:
                break

    if not ban_info:
        return {"success": True, "banned": False, "discord_id": discord_id, "vrchat_id": vrchat_id}

    return {
        "success": True,
        "banned": True,
        "discord_id": discord_id,
        "vrchat_id": vrchat_id,
        "reason": ban_info.get("reason", "No reason provided"),
        "moderator_id": ban_info.get("moderator_id"),
        "timestamp": ban_info.get("timestamp"),
    }

async def apply_maintenance_presence(bot: commands.Bot, enabled: bool):
    if enabled:
        await bot.change_presence(status=discord.Status.invisible, activity=None)
        return

    await bot.change_presence(status=discord.Status.online)
    status_task = getattr(bot, "status_task", None)
    if status_task is not None:
        try:
            status_task.restart()
        except Exception as e:
            logging.warning(f"[AdminCore] Could not restart status loop: {e}")

def reload_vrchat_module() -> Optional[str]:
    try:
        importlib.reload(data_vrchat)
    except Exception as e:
        logging.error(f"[AdminCore] Failed to reload vrchat.py: {e}", exc_info=e)
        return f"vrchat.py: {type(e).__name__}: {e}"
    return None

async def reload_verification_cog(bot: commands.Bot) -> Optional[str]:
    try:
        importlib.reload(data_languages)
    except Exception as e:
        logging.error(f"[AdminCore] Failed to reload languages: {e}", exc_info=e)
        return f"languages.py: {type(e).__name__}: {e}"

    try:
        try:
            await bot.reload_extension(VERIFICATION_EXTENSION)
        except commands.ExtensionNotLoaded:
            await bot.load_extension(VERIFICATION_EXTENSION)
    except commands.ExtensionError as e:
        logging.error(f"[AdminCore] Failed to reload {VERIFICATION_EXTENSION}: {e}", exc_info=e)
        cause = getattr(e, "original", None) or e
        return f"{type(cause).__name__}: {cause}"
    return None

async def perform_set_maintenance(bot: commands.Bot, enabled: bool) -> dict:
    if await get_maintenance_mode() == enabled:
        return {"success": False, "error": f"Maintenance mode is already {'on' if enabled else 'off'}."}

    if enabled:
        await set_maintenance_mode(True)
        await apply_maintenance_presence(bot, True)
        return {
            "success": True,
            "maintenance": True,
            "message": "Maintenance mode is ON. The bot now appears offline and the Age Verify button shows a maintenance notice.",
        }

    error = reload_vrchat_module()
    if error:
        return {
            "success": False,
            "error": f"VRChat module failed to reload, so maintenance mode is still ON. Fix the error and try again.\n{error}",
        }

    error = await reload_verification_cog(bot)
    if error:
        return {
            "success": False,
            "error": f"Verification cog failed to reload, so maintenance mode is still ON. Fix the error and try again.\n{error}",
        }

    admin_error = reload_admin_ids()

    await set_maintenance_mode(False)
    await apply_maintenance_presence(bot, False)

    message = "Maintenance mode is OFF. The VRChat module and verification cog were reloaded and the panel check is running in the background."
    if admin_error:
        message += f"\n⚠️ Admin list could not be reloaded, keeping the previous list: {admin_error}"
    else:
        message += f"\nAdmin list reloaded ({len(_allowed_ids)} admin(s))."

    return {"success": True, "maintenance": False, "message": message}
