import random, discord, string, asyncio, re, logging, os, json, hashlib, importlib, time

from typing import NamedTuple, Optional
from datetime import datetime
from discord import app_commands, Interaction, ui, ButtonStyle
from discord.ext import commands

from settings import PRIMARY_SERVER, GLOBAL_LOG_CHANNEL_ID
import data.languages as _languages_module
from data.vrchat import (
    get_vrchat_user,
    get_vrchat_bio,
)
from data.sanitize import escape_link_text, find_vrchat_id
from data.database import (
    get_server_settings,
    get_vrchat_id_from_discord,
    is_vrchat_id_verified,
    add_verified_user,
    save_server_settings,
    get_verified_among,
    delete_server_settings,
    is_banned,
    is_pair_banned,
    get_maintenance_mode,
    remove_verified_user,
)
from data.languages import (
    LANGUAGES,
    SITE,
    DEFAULT_LANGUAGE,
    get_language,
    get_start_text,
    get_buttons,
    localize,
    get_bio_panel_text,
    get_panel_subtitle,
    get_text,
    get_notice_titles,
    describe_language,
    get_wizard_text,
    get_vrc_modal_text,
    codes_for_verify_label,
    get_lang_select_text,
    HIDDEN_SEQUENCES,
    HIDDEN_UNLOCK_LABELS,
)

importlib.reload(_languages_module)

PANEL_STATE_FILE = os.path.join(os.path.dirname(__file__), "..", "utils", "panel_state.json")
MAINTENANCE_NOTICE = get_text("maintenance", DEFAULT_LANGUAGE)

HIDDEN_LANGUAGE_WINDOW = 300
LOG_DELAY_SECONDS = 10
_puzzle_progress: dict[int, tuple[list[str], float]] = {}


def record_language_pick(user_id: int, code: str) -> list[str]:
    sequences = {lang: seq for lang, seq in HIDDEN_SEQUENCES.items() if seq}
    if not sequences:
        return []

    longest = max(len(seq) for seq in sequences.values())
    picks, last = _puzzle_progress.get(user_id, ([], 0.0))
    if time.monotonic() - last > HIDDEN_LANGUAGE_WINDOW:
        picks = []
    picks = (picks + [code])[-longest:]

    unlocked = [lang for lang, seq in sequences.items() if picks[-len(seq):] == seq]
    if unlocked:
        _puzzle_progress.pop(user_id, None)
    else:
        _puzzle_progress[user_id] = (picks, time.monotonic())
    return unlocked

def language_chunks(size: int = 25) -> list[list]:
    langs = list(LANGUAGES.values())
    return [langs[i:i + size] for i in range(0, len(langs), size)]

def log_invalid_selects(components, path: str = "root"):
    for i, comp in enumerate(components or []):
        p = f"{path}.{i}"
        opts = getattr(comp, "options", None)
        if opts is not None and not (1 <= len(opts) <= 25):
            logging.error(f"[Select Check] {p}: {len(opts)} options")
        for attr in ("children", "components"):
            log_invalid_selects(getattr(comp, attr, None), p)
        accessory = getattr(comp, "accessory", None)
        if accessory is not None:
            log_invalid_selects([accessory], p)

def generate_code(prefix: str = "AVS-") -> str:
    clean_prefix = prefix.strip() if prefix else "AVS-"
    return clean_prefix + "".join(random.choices(string.ascii_uppercase + string.digits, k=6))

def sep() -> ui.Separator:
    return ui.Separator(visible=True, spacing=discord.SeparatorSpacing.small)

def static_layout(*items) -> ui.LayoutView:
    view = ui.LayoutView(timeout=None)
    for item in items:
        view.add_item(item)
    return view

def notice(text: str, language=None) -> ui.LayoutView:
    icon, _, body = text.partition(" ")
    body = body.strip()
    kind = {"❌": "error", "✅": "success", "⚠": "warning"}.get(icon.rstrip("️"))
    colour = {
        "error": discord.Color.red(),
        "success": discord.Color.green(),
        "warning": discord.Color.orange(),
    }.get(kind, discord.Color.blurple())
    title = get_notice_titles(language).get(kind, "Notice")

    first, _, rest = body.partition("\n")
    bold = re.fullmatch(r"\*\*(.+)\*\*", first.strip())
    if bold:
        title, body = bold.group(1), rest.strip()

    items = [ui.TextDisplay(f"# {icon} {title}")]
    if body:
        items += [sep(), ui.TextDisplay(body)]
    return static_layout(ui.Container(*items, accent_colour=colour))

def log_layout(title: str, colour: discord.Colour, fields: list, footer: Optional[str] = None, caution: Optional[str] = None) -> ui.LayoutView:
    details = "\n".join(f"**{name}:** {value}" for name, value in fields)
    if footer:
        details += f"\n{footer}"
    view = static_layout(
        ui.Container(
            ui.TextDisplay(f"# {title}"),
            sep(),
            ui.TextDisplay(details),
            accent_colour=colour
        )
    )
    if caution:
        heading = get_text("caution_title", caution)
        body = get_text("caution_body", caution)
        view.add_item(ui.Container(
            ui.TextDisplay(f"# ⚠️ {heading}"),
            sep(),
            ui.TextDisplay(body),
            accent_colour=discord.Color.red()
        ))
    return view

class Moment(NamedTuple):
    at: datetime
    clock: float

def current_moment() -> Moment:
    return Moment(discord.utils.utcnow(), time.monotonic())

async def send_log(channel: discord.TextChannel, title: str, colour: discord.Colour, fields: list, verified: Optional[Moment] = None, caution: Optional[str] = None):
    def is_late() -> bool:
        return verified is not None and time.monotonic() - verified.clock > LOG_DELAY_SECONDS

    def build(late: bool) -> ui.LayoutView:
        footer = f"Verified at <t:{int(verified.at.timestamp())}:F>" if late else None
        return log_layout(title, colour, fields, footer, caution)

    late = is_late()
    message = await channel.send(view=build(late), allowed_mentions=discord.AllowedMentions.none())

    if not late and is_late():
        try:
            await message.edit(view=build(True), allowed_mentions=discord.AllowedMentions.none())
        except discord.HTTPException as e:
            logging.warning(f"[Log] Could not add the delayed timestamp: {e}")

async def maintenance_blocked(interaction: Interaction, language: Optional[str] = None) -> bool:
    if not await get_maintenance_mode():
        return False
    if language is None and interaction.guild_id:
        language = (await get_server_settings(interaction.guild_id)).get("language")
    view = notice(get_text("maintenance", language), language)
    if interaction.response.is_done():
        await interaction.followup.send(view=view, ephemeral=True)
    else:
        await interaction.response.send_message(view=view, ephemeral=True)
    return True

def language_from_locale(locale) -> Optional[str]:
    code = str(locale or "")
    if code in LANGUAGES:
        return code
    primary = code.split("-")[0]
    return primary if primary in LANGUAGES else None

def has_age_button(components) -> bool:
    for comp in components:
        if getattr(comp, "custom_id", None) == "ageverify_start":
            return True

        children = getattr(comp, "children", None)
        if children and has_age_button(children):
            return True

        accessory = getattr(comp, "accessory", None)
        if accessory is not None and has_age_button([accessory]):
            return True

    return False

async def verification_blocked(interaction: Interaction, vrchat_id: str, language: Optional[str]) -> bool:
    enforce_bans = (await get_server_settings(interaction.guild_id))["global_bans"]

    if enforce_bans and await is_banned(interaction.user.id):
        await interaction.followup.send(view=notice(get_text("banned_discord", language), language), ephemeral=True)
        return True

    if enforce_bans and await is_banned(vrchat_id):
        await interaction.followup.send(view=notice(get_text("banned_vrchat", language), language), ephemeral=True)
        return True

    existing_vrc_id = await get_vrchat_id_from_discord(interaction.user.id)
    if existing_vrc_id:
        await interaction.followup.send(view=notice(get_text("linked_discord", language, vrc_id=existing_vrc_id), language), ephemeral=True)
        return True

    if await is_vrchat_id_verified(vrchat_id):
        await interaction.followup.send(view=notice(get_text("linked_vrchat", language, vrc_id=vrchat_id), language), ephemeral=True)
        return True

    return False

async def finalize_verification(bot: commands.Bot, cog: commands.Cog, interaction: Interaction, vrchat_id: str, language: Optional[str]) -> bool:
    if not await add_verified_user(interaction.user.id, vrchat_id):
        await interaction.followup.send(view=notice(get_text("linked_vrchat", language, vrc_id=vrchat_id), language), ephemeral=True)
        return False

    verified = current_moment()
    origin_role_added = False
    banned = await is_pair_banned(interaction.user.id, vrchat_id)

    for guild in bot.guilds:
        member = guild.get_member(interaction.user.id)
        if not member:
            continue

        settings = await get_server_settings(guild.id)
        role_id = settings.get("verified_role")
        required_role_id = settings.get("required_role")

        if not role_id:
            continue

        if banned and settings["global_bans"]:
            continue

        if guild.id != interaction.guild_id and not settings["global_sync"]:
            continue

        if required_role_id:
            req_role = guild.get_role(required_role_id)
            if req_role and req_role not in member.roles:
                continue

        role = guild.get_role(role_id)
        if role and role not in member.roles:
            is_origin = (guild.id == interaction.guild_id)

            audit_reason = (
                "O-SAVS Automated Verification" if is_origin
                else "O-SAVS Auto-Role: Global Verification Sync"
            )

            log_reason = (
                "Initial profile verification via code" if is_origin
                else "Global Verification Sync"
            )

            try:
                await member.add_roles(role, reason=audit_reason)
                if is_origin:
                    origin_role_added = True
            except (discord.Forbidden, discord.HTTPException) as e:
                logging.error(f"[Verify Log Error - {guild.id}] {e}")

            try:
                await cog.send_verify_log(
                    guild=guild,
                    action="User Verified",
                    member=member,
                    vrchat_id=vrchat_id,
                    operator=interaction.user if is_origin else bot.user,
                    reason=log_reason,
                    verified=verified
                )
            except Exception as e:
                logging.error(f"[Verify Log Error - {guild.id}] {e}")

    await cog.send_global_log(
        action="User Verified",
        user=interaction.user,
        vrchat_id=vrchat_id,
        origin_guild=interaction.guild,
        reason="This user is on the global ban list (the origin server has it disabled)" if banned else None,
        verified=verified
    )

    success_msg = get_text("verified" if origin_role_added else "linked", language, guild=interaction.guild.name)
    await interaction.followup.send(view=notice(success_msg, language), ephemeral=True)
    return True

class BioCheckButton(ui.Button):
    def __init__(self, bio_view: "BioCheckView", language: str = DEFAULT_LANGUAGE):
        super().__init__(label=get_buttons(language)[1], style=ButtonStyle.success)
        self.bio_view = bio_view

    async def callback(self, interaction: Interaction):
        if await maintenance_blocked(interaction, self.bio_view.language):
            return
        await self.bio_view.run_check(interaction)

class BioCheckView(ui.LayoutView):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, user_id: str, code: str, settings: dict, username: str = "Unknown User"):
        super().__init__(timeout=300)
        self.bot = bot
        self.cog = cog
        self.user_id = user_id
        self.code = code
        self.settings = settings
        self.username = username
        self.language = settings.get("language") or DEFAULT_LANGUAGE

        self.build()

    def build(self):
        self.clear_items()

        title, subtitle, instruction, after = get_bio_panel_text(self.language, self.username)

        self.add_item(ui.Container(
            ui.TextDisplay(f"# 🔐 {title}"),
            ui.TextDisplay(f"-# {subtitle}"),
            sep(),
            ui.Section(
                ui.TextDisplay(instruction),
                ui.TextDisplay(f"# `{self.code}`"),
                ui.TextDisplay(after),
                accessory=BioCheckButton(self, self.language)
            ),
        ))

    async def run_check(self, interaction: Interaction):
        await interaction.response.defer(ephemeral=True)

        language = self.language

        if await verification_blocked(interaction, self.user_id, language):
            self.stop()
            return

        user_data = await get_vrchat_bio(self.user_id)

        if not user_data:
            return await interaction.followup.send(view=notice(get_text("fetch_failed", language), language), ephemeral=True)

        bio = user_data.get("bio", "") or ""

        if self.code not in bio:
            return await interaction.followup.send(view=notice(get_text("code_missing", language), language), ephemeral=True)

        if not user_data.get("verification"):
            return await interaction.followup.send(view=notice(get_text("not_age_verified", language), language), ephemeral=True)

        await finalize_verification(self.bot, self.cog, interaction, self.user_id, language)
        self.stop()

def _iter_components(components):
    for comp in components or []:
        yield comp
        for attr in ("children", "components"):
            yield from _iter_components(getattr(comp, attr, None))
        accessory = getattr(comp, "accessory", None)
        if accessory is not None:
            yield accessory

def panel_language_from_message(interaction: Interaction, server_language: Optional[str] = None) -> Optional[str]:
    message = interaction.message
    if message is None:
        return None
    for comp in _iter_components(getattr(message, "components", None)):
        if getattr(comp, "custom_id", None) != "ageverify_start":
            continue
        matches = codes_for_verify_label(getattr(comp, "label", None))
        if not matches:
            return None
        return server_language if server_language in matches else matches[0]
    return None

class AgeVerifyButton(ui.Button):
    def __init__(self, language: str = DEFAULT_LANGUAGE, ephemeral: bool = False):
        super().__init__(label=get_buttons(language)[0], style=ButtonStyle.primary, custom_id="ageverify_start")
        self.language = language if ephemeral else None

    async def callback(self, interaction: Interaction):
        language = self.language
        if language is None:
            settings = await get_server_settings(interaction.guild_id)
            server_language = settings.get("language")
            language = panel_language_from_message(interaction, server_language) or server_language

        if await maintenance_blocked(interaction, language):
            return

        vrchat_id = await get_vrchat_id_from_discord(interaction.user.id)
        if vrchat_id:
            cog = interaction.client.get_cog("Verification")
            return await cog.grant_existing_verification(interaction, vrchat_id, language)

        await interaction.response.send_modal(VRChatUsername(language))

def render_steps(lang) -> str:
    lines = []
    for i, step in enumerate(lang.steps, 1):
        lines.append(f"{i}. " + localize(step.replace("{site}", SITE), lang.code))
    return "\n".join(lines) + "\n\n" + lang.done

class LanguageSelect(ui.Select):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, server_language: str, chunk: list, index: int, on_pick=None):
        texts = get_lang_select_text(server_language)
        placeholder = texts[0] if index == 0 else texts[1]
        super().__init__(
            placeholder=placeholder,
            min_values=1,
            max_values=1,
            custom_id=f"ageverify_language_{index + 1}",
            options=[
                discord.SelectOption(
                    label=lang.native,
                    value=lang.code,
                    description=describe_language(lang, server_language),
                    emoji=lang.emoji,
                )
                for lang in chunk
            ],
        )
        self.bot = bot
        self.cog = cog
        self.server_language = server_language
        self.on_pick = on_pick

    async def callback(self, interaction: Interaction):
        code = self.values[0]
        if self.on_pick is not None:
            await self.on_pick(interaction, code)
            return

        if interaction.message is not None and interaction.message.flags.ephemeral:
            unlocked = record_language_pick(interaction.user.id, code)
            await interaction.response.edit_message(
                view=ConfirmCheck(self.bot, self.cog, code, ephemeral=True, unlocked=unlocked)
            )
            return

        settings = await get_server_settings(interaction.guild_id)
        await interaction.response.edit_message(
            view=ConfirmCheck(self.bot, self.cog, settings.get("language", DEFAULT_LANGUAGE))
        )
        if code in LANGUAGES:
            await interaction.followup.send(
                view=ConfirmCheck(self.bot, self.cog, code, ephemeral=True), ephemeral=True
            )

class LanguageModalView(ui.LayoutView):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, server_language: str = DEFAULT_LANGUAGE, on_pick=None):
        super().__init__(timeout=300)
        _, _, title, description = get_lang_select_text(server_language)
        rows = [
            ui.ActionRow(LanguageSelect(bot, cog, server_language, chunk, i, on_pick))
            for i, chunk in enumerate(language_chunks())
        ]
        self.add_item(ui.Container(
            ui.TextDisplay(f"# {title}"),
            ui.TextDisplay(description),
            sep(),
            *rows,
        ))

class LanguagePickerButton(ui.Button):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, language: str = DEFAULT_LANGUAGE, ephemeral: bool = False, on_pick=None):
        super().__init__(label="🌐 Change Language", style=ButtonStyle.secondary, custom_id="open_language_picker")
        self.bot = bot
        self.cog = cog
        self.language = language
        self.ephemeral = ephemeral
        self.on_pick = on_pick

    async def callback(self, interaction: Interaction):
        view = LanguageModalView(self.bot, self.cog, self.language, on_pick=self.on_pick)
        await interaction.response.send_message(view=view, ephemeral=True)

class HiddenLanguageButton(ui.Button):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, code: str):
        super().__init__(label=HIDDEN_UNLOCK_LABELS.get(code, "Switch language"), style=ButtonStyle.success)
        self.bot = bot
        self.cog = cog
        self.code = code

    async def callback(self, interaction: Interaction):
        await interaction.response.edit_message(
            view=ConfirmCheck(self.bot, self.cog, self.code, ephemeral=True)
        )

class ConfirmCheck(ui.LayoutView):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, language: str = DEFAULT_LANGUAGE, ephemeral: bool = False, unlocked: Optional[list] = None):
        super().__init__(timeout=900 if ephemeral else None)
        self.bot = bot
        self.cog = cog

        lang = get_language(language)
        start_heading, start_text = get_start_text(lang.code)

        self.add_item(ui.Container(
            ui.TextDisplay(f"# {lang.title}"),
            ui.TextDisplay(f"-# {get_panel_subtitle(lang.code)}"),
            sep(),
            ui.TextDisplay(f"## {lang.about_heading}"),
            ui.TextDisplay(lang.about),
        ))

        row = [LanguagePickerButton(bot, cog, lang.code, ephemeral)]
        if unlocked and ephemeral:
            row.extend(HiddenLanguageButton(bot, cog, code) for code in unlocked[:4])

        items = [
            ui.Section(
                ui.TextDisplay(f"## {start_heading}"),
                ui.TextDisplay(start_text),
                accessory=AgeVerifyButton(lang.code, ephemeral)
            ),
            sep(),
            ui.TextDisplay(f"## {lang.how_heading}"),
            ui.TextDisplay(render_steps(lang)),
            sep(),
            ui.ActionRow(*row)
        ]

        self.add_item(ui.Container(*items))

class VRChatUsername(ui.Modal):
    def __init__(self, language: Optional[str] = None):
        title, label = get_vrc_modal_text(language)
        super().__init__(title=title, timeout=None)
        self.language = language
        self.userID = ui.TextInput(
            label=label,
            style=discord.TextStyle.short,
            placeholder="usr_...",
            required=True,
            max_length=128
        )
        self.add_item(self.userID)

    async def on_submit(self, modal_interaction: Interaction):
        if await maintenance_blocked(modal_interaction, self.language):
            return

        await modal_interaction.response.defer(ephemeral=True)

        settings = await get_server_settings(modal_interaction.guild_id)
        language = self.language or settings.get("language")

        required_role_id = settings.get("required_role")
        if required_role_id:
            req_role = modal_interaction.guild.get_role(required_role_id)
            if req_role and req_role not in modal_interaction.user.roles:
                return await modal_interaction.followup.send(view=notice(get_text("required_role", language, role=req_role.mention), language), ephemeral=True)

        existing_vrc_id = await get_vrchat_id_from_discord(modal_interaction.user.id)
        if existing_vrc_id:
            return await modal_interaction.followup.send(view=notice(get_text("linked_discord", language, vrc_id=existing_vrc_id), language), ephemeral=True)

        if settings["global_bans"] and await is_banned(modal_interaction.user.id):
            return await modal_interaction.followup.send(view=notice(get_text("banned_discord", language), language), ephemeral=True)

        user_input = self.userID.value.strip()
        clean_id = find_vrchat_id(user_input)

        if not clean_id:
            invalid_layout = static_layout(
                ui.Container(
                    ui.TextDisplay(f"# {get_text('invalid_title', language)}"),
                    sep(),
                    ui.TextDisplay(get_text("invalid_body", language, input=user_input)),
                    accent_colour=discord.Color.red()
                )
            )
            return await modal_interaction.followup.send(view=invalid_layout, ephemeral=True)

        if settings["global_bans"] and await is_banned(clean_id):
            return await modal_interaction.followup.send(view=notice(get_text("banned_vrchat", language), language), ephemeral=True)

        if await is_vrchat_id_verified(clean_id):
            return await modal_interaction.followup.send(view=notice(get_text("linked_vrchat", language, vrc_id=clean_id), language), ephemeral=True)

        prefix = settings.get("av_start_code") or "AVS-"
        code = generate_code(prefix)

        user_data = await get_vrchat_user(clean_id)
        username = user_data.get("username", "Unknown User") if user_data else "Unknown User"

        cog = modal_interaction.client.get_cog("Verification")
        view_settings = {**settings, "language": self.language or settings.get("language")}
        view = BioCheckView(modal_interaction.client, cog, clean_id, code, view_settings, username)

        await modal_interaction.followup.send(view=view, ephemeral=True)

class PrefixModal(ui.Modal, title="Custom Verification Prefix"):
    prefix_input = ui.TextInput(
        label="Verification Code Prefix",
        placeholder="AVS-",
        default="AVS-",
        max_length=7,
        required=True
    )

    def __init__(self, wizard_view: "SetupWizardView"):
        super().__init__()
        self.wizard_view = wizard_view

    async def on_submit(self, interaction: Interaction):
        val = self.prefix_input.value.strip() or "AVS-"
        if not val.endswith("-"):
            val += "-"
        self.wizard_view.selected_prefix = val
        await self.wizard_view.update_wizard(interaction)

class WizardRoleSelect(ui.RoleSelect):
    def __init__(self, wizard: "SetupWizardView", step: str):
        t = get_wizard_text(wizard.selected_language)
        placeholder = (
            f"2. {t['ph_verified']}" if step == "verified"
            else f"3. {t['ph_required']}"
        )
        current = wizard.selected_role if step == "verified" else wizard.required_role
        super().__init__(
            placeholder=placeholder,
            min_values=1,
            max_values=1,
            default_values=[current] if current else []
        )
        self.wizard = wizard
        self.step = step

    async def callback(self, interaction: Interaction):
        role = self.values[0]

        if self.step == "verified":
            bot_top_role = interaction.guild.me.top_role
            if role >= bot_top_role:
                return await interaction.response.send_message(view=notice(f"❌ I cannot assign {role.mention} because it is higher than or equal to my highest role ({bot_top_role.mention})."), ephemeral=True)
            self.wizard.selected_role = role
        else:
            self.wizard.required_role = role

        await self.wizard.update_wizard(interaction)

class WizardChannelSelect(ui.ChannelSelect):
    def __init__(self, wizard: "SetupWizardView"):
        super().__init__(
            placeholder=f"4. {get_wizard_text(wizard.selected_language)['ph_channel']}",
            channel_types=[discord.ChannelType.text],
            min_values=1,
            max_values=1,
            default_values=[wizard.selected_channel] if wizard.selected_channel else []
        )
        self.wizard = wizard

    async def callback(self, interaction: Interaction):
        text_channel = interaction.guild.get_channel(self.values[0].id)

        if not isinstance(text_channel, discord.TextChannel):
            return await interaction.response.send_message(view=notice("❌ Could not resolve that text channel. Please try again."), ephemeral=True)

        self.wizard.selected_channel = text_channel
        await self.wizard.update_wizard(interaction)

class WizardMultiLanguageSelect1(ui.Select):
    def __init__(self, wizard: "SetupWizardView"):
        all_langs = list(LANGUAGES.values())
        chunk1 = all_langs[:25]
        super().__init__(
            placeholder=f"1. {get_wizard_text(wizard.selected_language)['ph_language']} (1-25)",
            min_values=1,
            max_values=1,
            options=[
                discord.SelectOption(
                    label=lang.native,
                    value=lang.code,
                    description=describe_language(lang, wizard.selected_language),
                    emoji=lang.emoji,
                    default=(lang.code == wizard.selected_language),
                )
                for lang in chunk1
            ],
        )
        self.wizard = wizard

    async def callback(self, interaction: Interaction):
        self.wizard.selected_language = self.values[0]
        await self.wizard.update_wizard(interaction)

class WizardMultiLanguageSelect2(ui.Select):
    def __init__(self, wizard: "SetupWizardView"):
        all_langs = list(LANGUAGES.values())
        chunk2 = all_langs[25:]
        super().__init__(
            placeholder=f"1. {get_wizard_text(wizard.selected_language)['ph_language']} (26-40)",
            min_values=1,
            max_values=1,
            options=[
                discord.SelectOption(
                    label=lang.native,
                    value=lang.code,
                    description=describe_language(lang, wizard.selected_language),
                    emoji=lang.emoji,
                    default=(lang.code == wizard.selected_language),
                )
                for lang in chunk2
            ],
        )
        self.wizard = wizard

    async def callback(self, interaction: Interaction):
        self.wizard.selected_language = self.values[0]
        await self.wizard.update_wizard(interaction)

class ClearPreRoleButton(ui.Button):
    def __init__(self, wizard: "SetupWizardView"):
        super().__init__(label=get_wizard_text(wizard.selected_language)["btn_clear"], style=ButtonStyle.secondary)
        self.wizard = wizard

    async def callback(self, interaction: Interaction):
        self.wizard.required_role = None
        await self.wizard.update_wizard(interaction)

class SetPrefixButton(ui.Button):
    def __init__(self, wizard: "SetupWizardView"):
        super().__init__(label=get_wizard_text(wizard.selected_language)["btn_prefix"], style=ButtonStyle.secondary)
        self.wizard = wizard

    async def callback(self, interaction: Interaction):
        await interaction.response.send_modal(PrefixModal(self.wizard))

class GlobalToggleSelect(ui.Select):
    def __init__(self, wizard: "SetupWizardView", setting: str):
        language = wizard.selected_language
        enabled = getattr(wizard, setting)
        super().__init__(
            options=[
                discord.SelectOption(label=get_text("opt_keep_on", language), value="on", emoji="✅", default=enabled),
                discord.SelectOption(label=get_text("opt_turn_off", language), value="off", emoji="✖️", default=not enabled)
            ]
        )
        self.wizard = wizard
        self.setting = setting

    async def callback(self, interaction: Interaction):
        setattr(self.wizard, self.setting, self.values[0] == "on")
        await self.wizard.update_wizard(interaction)

class WhatsThisButton(ui.Button):
    def __init__(self, wizard: "SetupWizardView", setting: str):
        super().__init__(
            label=get_text("btn_whats_this", wizard.selected_language),
            emoji="❔",
            style=ButtonStyle.secondary
        )
        self.wizard = wizard
        self.setting = setting

    async def callback(self, interaction: Interaction):
        language = self.wizard.selected_language
        view = static_layout(
            ui.Container(
                ui.TextDisplay(f"# ❔ {get_text(f'name_{self.setting}', language)}"),
                sep(),
                ui.TextDisplay(get_text(f"help_{self.setting}", language)),
                accent_colour=discord.Color.blurple()
            )
        )
        await interaction.response.send_message(view=view, ephemeral=True)

def toggle_items(wizard: "SetupWizardView", number: int, setting: str) -> tuple[ui.Section, ui.ActionRow]:
    language = wizard.selected_language
    name = get_text(f"name_{setting}", language)
    return (
        ui.Section(
            ui.TextDisplay(f"### {number}. {name}"),
            accessory=WhatsThisButton(wizard, setting)
        ),
        ui.ActionRow(GlobalToggleSelect(wizard, setting))
    )

class FinishSetupButton(ui.Button):
    def __init__(self, wizard: "SetupWizardView"):
        super().__init__(label=get_wizard_text(wizard.selected_language)["btn_finish"], style=ButtonStyle.success, disabled=not wizard.is_ready())
        self.wizard = wizard

    async def callback(self, interaction: Interaction):
        await self.wizard.finish_setup(interaction)

class SetupWizardView(ui.LayoutView):
    def __init__(self, bot: commands.Bot, cog: commands.Cog, author: discord.Member, log_channel: discord.TextChannel, language: str = DEFAULT_LANGUAGE, global_bans: bool = True, global_sync: bool = True):
        super().__init__(timeout=300)
        self.bot = bot
        self.cog = cog
        self.author = author
        self.log_channel = log_channel

        self.selected_role: Optional[discord.Role] = None
        self.required_role: Optional[discord.Role] = None
        self.selected_channel: Optional[discord.TextChannel] = None
        self.selected_prefix: str = "AVS-"
        self.selected_language: str = language if language in LANGUAGES else DEFAULT_LANGUAGE
        self.global_bans: bool = global_bans
        self.global_sync: bool = global_sync

        self.build()

    async def interaction_check(self, interaction: Interaction) -> bool:
        if interaction.user.id != self.author.id:
            await interaction.response.send_message(view=notice("❌ Only the command invoker can control this wizard."), ephemeral=True)
            return False
        return True

    def is_ready(self) -> bool:
        return bool(self.selected_role and self.selected_channel)

    def build(self):
        self.clear_items()

        t = get_wizard_text(self.selected_language)
        role_str = self.selected_role.mention if self.selected_role else f"❌ *{t['not_selected']}*"
        req_role_str = self.required_role.mention if self.required_role else f"🔹 *{t['none_optional']}*"
        channel_str = self.selected_channel.mention if self.selected_channel else f"❌ *{t['not_selected']}*"
        language_obj = get_language(self.selected_language)
        language_str = f"{language_obj.emoji} {language_obj.native}"

        footer = t["footer_ready"] if self.is_ready() else t["footer_not_ready"]

        self.add_item(ui.Container(
            ui.TextDisplay(
                f"# ⚙️ O-SAVS {t['title']}\n-# {t['subtitle']}\n"
                f"{t['intro']}\n\n"
                f"**{t['log_created']}:** {self.log_channel.mention}"
            ),
            ui.TextDisplay(f"### 1. {t['h_language']}\n{language_str}"),
            ui.ActionRow(WizardMultiLanguageSelect1(self)),
            ui.ActionRow(WizardMultiLanguageSelect2(self)),
        ))

        self.add_item(ui.Container(
            ui.TextDisplay(f"### 2. {t['h_verified']}\n{role_str}"),
            ui.ActionRow(WizardRoleSelect(self, "verified")),
            sep(),
            ui.Section(
                ui.TextDisplay(f"### 3. {t['h_required']}\n{req_role_str}"),
                accessory=ClearPreRoleButton(self)
            ),
            ui.ActionRow(WizardRoleSelect(self, "required")),
            sep(),
            ui.TextDisplay(f"### 4. {t['h_channel']}\n{channel_str}"),
            ui.ActionRow(WizardChannelSelect(self)),
            sep(),
            ui.Section(
                ui.TextDisplay(f"### 5. {t['h_prefix']}\n`{self.selected_prefix}`"),
                accessory=SetPrefixButton(self)
            ),
            sep(),
            *toggle_items(self, 6, "global_bans"),
            *toggle_items(self, 7, "global_sync"),
        ))

        self.add_item(ui.Container(
            ui.Section(
                ui.TextDisplay(f"### {t['finish']}\n{footer}"),
                accessory=FinishSetupButton(self)
            ),
        ))

    async def update_wizard(self, interaction: Interaction):
        self.build()
        await interaction.response.edit_message(view=self, allowed_mentions=discord.AllowedMentions.none())

    async def finish_setup(self, interaction: Interaction):
        await interaction.response.defer(ephemeral=True)

        guild = interaction.guild
        verified_role = self.selected_role
        required_role = self.required_role
        verify_channel = self.selected_channel
        prefix = self.selected_prefix
        language = self.selected_language
        language_obj = get_language(language)
        language_label = f"{language_obj.emoji} {language_obj.native}"
        target_log_channel = self.log_channel
        global_bans = self.global_bans
        global_sync = self.global_sync
        bans_label = "Enabled" if global_bans else "Disabled"
        sync_label = "Enabled" if global_sync else "Disabled"

        await save_server_settings(
            guild_id=guild.id,
            verified_role=verified_role.id,
            verify_channel=verify_channel.id,
            verification_logs=target_log_channel.id,
            av_start_code=prefix,
            required_role=required_role.id if required_role else None,
            language=language,
            global_bans=global_bans,
            global_sync=global_sync
        )

        thank_you_layout = static_layout(
            ui.Container(
                ui.TextDisplay("# Thank you for using O-SAVS!"),
                ui.TextDisplay("-# CONFIGURATION UPDATED"),
                sep(),
                ui.TextDisplay(
                    "O-SAVS (Open-Source Age Verification System) configuration has been updated for this server."
                ),
                ui.TextDisplay(
                    f"**Verified Role:** {verified_role.mention}\n"
                    f"**Required Pre-Role:** {required_role.mention if required_role else 'None'}\n"
                    f"**Verify Channel:** {verify_channel.mention}\n"
                    f"**Verification Logs:** {target_log_channel.mention}\n"
                    f"**Code Prefix:** `{prefix}`\n"
                    f"**Server Language:** {language_label}\n"
                    f"**Global Ban List:** {bans_label}\n"
                    f"**Global Verification Sync:** {sync_label}"
                ),
                sep(),
                ui.TextDisplay(
                    "Noodle would personally like to thank you for using O-SAVS, we hope you enjoy the system and if you have any issues and or suggestions feel free to reach out in [Noodle's Nexus](https://discord.gg/PeXzxBeUcB)!"
                ),
            )
        )
        try:
            await target_log_channel.send(view=thank_you_layout, allowed_mentions=discord.AllowedMentions.none())
        except discord.Forbidden as e:
            logging.error(f"[Setup Log Error - {guild.id}] {e}")

        try:
            await verify_channel.send(view=ConfirmCheck(self.bot, self.cog, language))
        except discord.Forbidden:
            return await interaction.followup.send(view=notice(f"⚠️ Settings saved, but lacked permissions to send panel in {verify_channel.mention}."), ephemeral=True)

        if global_bans:
            role_holders = await get_verified_among([m.id for m in verified_role.members])
            for member in list(verified_role.members):
                if not await is_pair_banned(member.id, role_holders.get(member.id)):
                    continue
                try:
                    await member.remove_roles(verified_role, reason="O-SAVS setup: Global ban list enabled")
                    await asyncio.sleep(0.5)
                except (discord.Forbidden, discord.HTTPException) as e:
                    logging.error(f"[Setup Log Error - {guild.id}] {e}")

        verified_lookup = await get_verified_among([m.id for m in guild.members]) if global_sync else {}
        synced_count = 0

        for discord_id, vrchat_id in verified_lookup.items():
            member = guild.get_member(discord_id)
            if member and verified_role not in member.roles:
                if required_role and required_role not in member.roles:
                    continue
                if global_bans and await is_pair_banned(discord_id, vrchat_id):
                    continue

                try:
                    verified = current_moment()
                    await member.add_roles(verified_role, reason="O-SAVS setup: Syncing global verification")
                    synced_count += 1
                    await self.cog.send_verify_log(
                        guild=guild,
                        action="User Verified",
                        member=member,
                        vrchat_id=vrchat_id,
                        operator=interaction.user,
                        reason="O-SAVS setup: Syncing existing global verification",
                        verified=verified
                    )
                    await asyncio.sleep(0.5)
                except discord.Forbidden as e:
                    logging.error(f"[Setup Log Error - {guild.id}] {e}")

        self.stop()

        final_layout = static_layout(
            ui.Container(
                ui.TextDisplay("# ✅ Setup Complete!"),
                ui.TextDisplay("-# O-SAVS CONFIGURATION"),
                sep(),
                ui.TextDisplay(f"O-SAVS is now active in **{guild.name}**!"),
                ui.TextDisplay(
                    f"- **Log Channel:** {target_log_channel.mention}\n"
                    f"- **Panel Channel:** {verify_channel.mention}\n"
                    f"- **Verified Role:** {verified_role.mention}\n"
                    f"- **Required Pre-Role:** {required_role.mention if required_role else 'None'}\n"
                    f"- **Code Prefix:** `{prefix}`\n"
                    f"- **Server Language:** {language_label}\n"
                    f"- **Global Ban List:** {bans_label}\n"
                    f"- **Global Verification Sync:** {sync_label}\n"
                    f"- **Synced Users:** `{synced_count}`"
                ),
                accent_colour=discord.Colour.green()
            )
        )

        await interaction.message.edit(view=final_layout, allowed_mentions=discord.AllowedMentions.none())
        await interaction.followup.send(view=notice("✅ Server setup completed successfully!"), ephemeral=True)

MAX_LISTED_SERVERS = 10

def split_heading(text: str) -> tuple[str, str]:
    first, _, body = text.partition("\n")
    return first.replace("**", ""), body.strip()

def format_server_list(names: list[str], language: Optional[str]) -> str:
    shown = [f"• {discord.utils.escape_mentions(discord.utils.escape_markdown(n))}" for n in names[:MAX_LISTED_SERVERS]]
    if len(names) > MAX_LISTED_SERVERS:
        shown.append(get_text("data_delete_more", language, count=len(names) - MAX_LISTED_SERVERS))
    return "\n".join(shown)

class DataDeletionButton(ui.Button):
    def __init__(self, deletion_view: "DataDeletionView", is_confirm: bool):
        label = get_text("data_delete_confirm_button" if is_confirm else "data_delete_cancel_button", deletion_view.language)
        super().__init__(label=label, style=ButtonStyle.danger if is_confirm else ButtonStyle.secondary)
        self.deletion_view = deletion_view
        self.is_confirm = is_confirm

    async def callback(self, interaction: Interaction):
        if self.is_confirm:
            await self.deletion_view.handle_confirm(interaction)
        else:
            await self.deletion_view.handle_cancel(interaction)

class DataDeletionView(ui.LayoutView):
    def __init__(self, cog: commands.Cog, user_id: int, language: Optional[str], servers: list[str], banned: bool):
        super().__init__(timeout=120)
        self.cog = cog
        self.user_id = user_id
        self.language = language
        self.servers = servers
        self.banned = banned
        self.message_interaction: Optional[Interaction] = None
        self._finished = False

        self.build()

    def build(self):
        self.clear_items()

        language = self.language
        heading, body = split_heading(get_text("data_delete_prompt", language))
        if self.servers:
            body += f"\n\n{get_text('data_delete_servers', language, count=len(self.servers))}\n{format_server_list(self.servers, language)}"
        if self.banned:
            body += f"\n\n-# {get_text('data_delete_ban_note', language)}"

        self.add_item(ui.Container(
            ui.TextDisplay(f"# {heading}"),
            sep(),
            ui.TextDisplay(body),
            sep(),
            ui.ActionRow(
                DataDeletionButton(self, True),
                DataDeletionButton(self, False),
                LanguagePickerButton(self.cog.bot, self.cog, language or DEFAULT_LANGUAGE, ephemeral=True, on_pick=self.change_language),
            ),
            accent_colour=discord.Color.orange(),
        ))

    async def apply_language(self, code: str):
        if self._finished or not self.message_interaction:
            return
        self.language = code
        self.build()
        try:
            await self.message_interaction.edit_original_response(view=self)
        except discord.HTTPException as e:
            logging.warning(f"[Data Deletion] Could not update language: {e}")

    async def change_language(self, interaction: Interaction, code: str):
        unlocked = record_language_pick(interaction.user.id, code)
        await self.apply_language(code)

        if unlocked and not self._finished:
            await interaction.response.edit_message(view=DeletionHiddenLanguageView(self, unlocked))
            return

        await interaction.response.defer()
        try:
            await interaction.delete_original_response()
        except discord.HTTPException:
            pass

    async def interaction_check(self, interaction: Interaction) -> bool:
        return interaction.user.id == self.user_id

    def _release(self):
        self._finished = True
        self.cog._deletions_open.discard(self.user_id)
        self.stop()

    async def handle_cancel(self, interaction: Interaction):
        if self._finished:
            return await interaction.response.defer()
        self._release()
        await interaction.response.edit_message(view=notice(get_text("data_delete_cancelled", self.language), self.language))

    async def handle_confirm(self, interaction: Interaction):
        if self._finished:
            return await interaction.response.defer()
        self._release()

        if await get_maintenance_mode():
            return await interaction.response.edit_message(
                view=notice(get_text("maintenance", self.language), self.language)
            )

        await interaction.response.edit_message(view=notice(get_text("data_delete_working", self.language), self.language))
        try:
            result = await self.cog.delete_user_data(interaction.user)
        except Exception:
            logging.exception("[Data Deletion] Could not delete user data")
            return await interaction.edit_original_response(
                view=notice(get_text("data_delete_failed", self.language), self.language)
            )

        if result["failed"]:
            text = get_text(
                "data_delete_done_partial", self.language,
                removed=result["removed"],
                servers=", ".join(discord.utils.escape_mentions(discord.utils.escape_markdown(n)) for n in result["failed"]),
            )
        else:
            text = get_text("data_delete_done", self.language, removed=result["removed"])
        await interaction.edit_original_response(view=notice(text, self.language))

    async def on_timeout(self):
        if self._finished:
            return
        self._release()
        if self.message_interaction:
            try:
                await self.message_interaction.edit_original_response(
                    view=notice(get_text("data_delete_expired", self.language), self.language)
                )
            except discord.HTTPException:
                pass

class DeletionHiddenLanguageButton(ui.Button):
    def __init__(self, deletion_view: "DataDeletionView", code: str):
        super().__init__(label=HIDDEN_UNLOCK_LABELS.get(code, "Switch language"), style=ButtonStyle.success)
        self.deletion_view = deletion_view
        self.code = code

    async def callback(self, interaction: Interaction):
        await interaction.response.defer()
        await self.deletion_view.apply_language(self.code)
        try:
            await interaction.delete_original_response()
        except discord.HTTPException:
            pass

class DeletionHiddenLanguageView(ui.LayoutView):
    def __init__(self, deletion_view: "DataDeletionView", unlocked: list):
        super().__init__(timeout=900)
        self.add_item(ui.Container(
            ui.ActionRow(*(DeletionHiddenLanguageButton(deletion_view, code) for code in unlocked[:4]))
        ))

class Verification(commands.Cog):
    def __init__(self, bot: commands.Bot):
        self.bot = bot
        self._has_synced = False
        self._deletions_open: set[int] = set()
        self._panel_view = ConfirmCheck(bot, self)
        self.bot.add_view(self._panel_view)

    async def send_global_log(self, action: str, user: discord.User | discord.Member, vrchat_id: str, origin_guild: Optional[discord.Guild] = None, reason: Optional[str] = None, verified: Optional[Moment] = None):
        if not GLOBAL_LOG_CHANNEL_ID or self.bot.get_guild(PRIMARY_SERVER) is None:
            return

        channel = self.bot.get_channel(GLOBAL_LOG_CHANNEL_ID)
        if not channel:
            try:
                channel = await self.bot.fetch_channel(GLOBAL_LOG_CHANNEL_ID)
            except (discord.NotFound, discord.HTTPException) as e:
                logging.error(f"[Global Log Error] {e}")
                return

        if not isinstance(channel, discord.TextChannel) or channel.guild.id != PRIMARY_SERVER:
            return

        vrc_user = await get_vrchat_user(vrchat_id)
        username = vrc_user.get("username", "Unknown User") if vrc_user else "Unknown User"

        fields = [
            ("Discord User", f"{user.mention} (`{user.id}`)"),
            ("VRChat Profile", f"[{escape_link_text(username)}](https://vrchat.com/home/user/{vrchat_id}) (`{vrchat_id}`)"),
        ]

        if origin_guild:
            fields.append(("Origin Server", f"**{origin_guild.name}** (`{origin_guild.id}`)"))
        else:
            fields.append(("Origin Server", "*Global Event / System Sync*"))

        if reason:
            fields.append(("Reason", reason))

        try:
            await send_log(channel, f"🌐 Global Audit: {action}", discord.Color.purple(), fields, verified)
        except (discord.Forbidden, discord.HTTPException) as e:
            logging.error(f"[Global Log Error] {e}")

    async def cog_load(self):
        if self.bot.is_ready() and not self._has_synced:
            self._has_synced = True

            if not getattr(self.bot, "_startup_sync_done", False):
                self.bot._startup_sync_done = True
                self.bot.loop.create_task(self.sync_offline_verifications())

            self.bot.loop.create_task(self.refresh_panels())

    def cog_unload(self):
        try:
            self._panel_view.stop()
        except Exception as e:
            logging.warning(f"[Verification] Could not remove persistent panel view on unload: {e}")

        try:
            store = self.bot._connection._view_store
            seen = set()
            for entry in list(store._views.values()):
                view = entry[0] if isinstance(entry, tuple) else entry
                if id(view) in seen:
                    continue
                seen.add(id(view))
                if type(view).__module__ == __name__:
                    view.stop()
        except Exception as e:
            logging.warning(f"[Verification] Could not stop old message views on unload: {e}")

    def load_panel_hash(self) -> Optional[str]:
        try:
            with open(PANEL_STATE_FILE, "r") as f:
                return json.load(f).get("panel_hash")
        except (FileNotFoundError, json.JSONDecodeError):
            return None

    def save_panel_hash(self, value: str):
        try:
            with open(PANEL_STATE_FILE, "w") as f:
                json.dump({"panel_hash": value}, f)
        except OSError as e:
            logging.error(f"[Panel Refresh Error] Could not save panel state: {e}")

    async def find_panel_message(self, channel: discord.TextChannel) -> Optional[discord.Message]:
        async for message in channel.history(limit=100):
            if message.author.id == self.bot.user.id and has_age_button(message.components):
                return message
        return None

    async def refresh_panels(self):
        await self.bot.wait_until_ready()

        new_hash = hashlib.sha256(
            json.dumps(
                {code: ConfirmCheck(self.bot, self, code).to_components() for code in LANGUAGES},
                sort_keys=True,
            ).encode()
        ).hexdigest()

        if self.load_panel_hash() == new_hash:
            logging.info("[Panel Refresh Log] Panel layout unchanged, nothing to update")
            return

        logging.info("[Panel Refresh Log] Panel layout changed, updating verification panels")

        updated_count = 0
        error_count = 0

        for guild in self.bot.guilds:
            settings = await get_server_settings(guild.id)
            channel_id = settings.get("verify_channel")
            if not channel_id:
                continue

            channel = guild.get_channel(channel_id)
            if not isinstance(channel, discord.TextChannel):
                continue

            try:
                message = await self.find_panel_message(channel)
                if message is None:
                    continue

                if getattr(message.flags, "components_v2", False):
                    try:
                        await message.edit(view=ConfirmCheck(self.bot, self, settings.get("language")))
                    except (discord.HTTPException, TypeError):
                        await channel.send(view=ConfirmCheck(self.bot, self, settings.get("language")))
                        await message.delete()
                else:
                    await channel.send(view=ConfirmCheck(self.bot, self, settings.get("language")))
                    await message.delete()

                updated_count += 1
                await asyncio.sleep(1)
            except (discord.Forbidden, discord.HTTPException) as e:
                logging.error(f"[Panel Refresh Error - {guild.id}] {e}")
                error_count += 1

        if error_count == 0:
            self.save_panel_hash(new_hash)

        logging.info(f"[Panel Refresh Log] Complete! Updated {updated_count} panel(s). Errors: {error_count}")

    async def send_verify_log(self, guild: discord.Guild, action: str, member: discord.Member, vrchat_id: str, operator: Optional[discord.User | discord.Member] = None, reason: Optional[str] = None, verified: Optional[Moment] = None):
        settings = await get_server_settings(guild.id)
        log_channel_id = settings.get("verification_logs") or settings.get("log_channel")
        if not log_channel_id:
            return

        log_channel = guild.get_channel(log_channel_id)
        if not isinstance(log_channel, discord.TextChannel):
            return

        vrc_user = await get_vrchat_user(vrchat_id)
        username = vrc_user.get("username", "Unknown User") if vrc_user else "Unknown User"

        active_operator = operator or self.bot.user

        fields = [
            ("User", f"{member.mention} (`{member.id}`)"),
            ("VRChat Account", f"[{escape_link_text(username)}](https://vrchat.com/home/user/{vrchat_id}) (`{vrchat_id}`)"),
            ("Operator", f"{active_operator.mention} (`{active_operator.id}`)"),
        ]

        if reason:
            fields.append(("Reason", reason))

        log_colour = discord.Color.blue() if "Link" in action or "Verified" in action else discord.Color.orange()

        caution = None
        if not settings["global_bans"] and await is_pair_banned(member.id, vrchat_id):
            caution = settings.get("language") or DEFAULT_LANGUAGE

        max_retries = 3
        for attempt in range(max_retries):
            try:
                await send_log(log_channel, f"🛡️ {action}", log_colour, fields, verified, caution)
                await asyncio.sleep(0.5)
                break
            except discord.Forbidden as e:
                logging.error(f"[Dispatch Log Error - {guild.id}] {e}")
                break
            except discord.HTTPException as e:
                if e.status == 429:
                    retry_after = getattr(e, "retry_after", 1)
                    logging.warning(f"[Dispatch Log Rate Limited - {guild.id}] Retrying in {retry_after}s: {e}")
                    await asyncio.sleep(retry_after)
                else:
                    logging.error(f"[Dispatch Log Error - {guild.id}] {e}")
                    break
            except Exception as e:
                logging.error(f"[Dispatch Log Error - {guild.id}] {e}")
                break

    async def grant_existing_verification(self, interaction: Interaction, vrchat_id: str, language: Optional[str]):
        await interaction.response.defer(ephemeral=True, thinking=True)

        async def reply(key: str, **values):
            await interaction.followup.send(view=notice(get_text(key, language, **values), language), ephemeral=True)

        guild = interaction.guild
        member = interaction.user
        settings = await get_server_settings(guild.id)

        if settings["global_bans"]:
            if await is_banned(member.id):
                return await reply("banned_discord")
            if await is_banned(vrchat_id):
                return await reply("banned_vrchat")

        required_role_id = settings.get("required_role")
        req_role = guild.get_role(required_role_id) if required_role_id else None
        if req_role and req_role not in member.roles:
            return await reply("required_role", role=req_role.mention)

        role_id = settings.get("verified_role")
        role = guild.get_role(role_id) if role_id else None
        if not role:
            return await reply("linked", guild=guild.name)

        if role not in member.roles:
            verified = current_moment()
            try:
                await member.add_roles(role, reason="O-SAVS: Verify button, existing global verification")
            except (discord.Forbidden, discord.HTTPException) as e:
                logging.error(f"[Verify Button Error - {guild.id}] {e}")
                return await reply("linked", guild=guild.name)

            try:
                await self.send_verify_log(
                    guild=guild,
                    action="User Verified",
                    member=member,
                    vrchat_id=vrchat_id,
                    operator=self.bot.user,
                    reason="Pressed Age Verify (existing global verification)",
                    verified=verified
                )
            except Exception as e:
                logging.error(f"[Verify Button Error - {guild.id}] {e}")

        await reply("verified_existing", guild=guild.name)

    async def servers_with_verified_role(self, user_id: int) -> list[str]:
        names = []
        for guild in self.bot.guilds:
            member = guild.get_member(user_id)
            if not member:
                continue
            try:
                role_id = (await get_server_settings(guild.id)).get("verified_role")
            except Exception:
                logging.exception(f"[Data Deletion - {guild.id}] Could not read settings for the preview")
                continue
            role = guild.get_role(role_id) if role_id else None
            if role and role in member.roles:
                names.append(guild.name)
        return names

    async def send_deletion_log(self, guild: discord.Guild, member: discord.Member, role_removed: bool):
        settings = await get_server_settings(guild.id)
        log_channel_id = settings.get("verification_logs") or settings.get("log_channel")
        log_channel = guild.get_channel(log_channel_id) if log_channel_id else None
        if not isinstance(log_channel, discord.TextChannel):
            return

        fields = [
            ("User", f"{member.mention} (`{member.id}`)"),
            ("Action", "Requested deletion of their O-SAVS data"),
            ("Result", "Verified role removed." if role_removed else "The verified role could not be removed. Please remove it manually."),
        ]
        colour = discord.Color.orange() if role_removed else discord.Color.red()
        try:
            await log_channel.send(
                view=log_layout("🗑️ Data Deletion", colour, fields),
                allowed_mentions=discord.AllowedMentions.none()
            )
        except discord.HTTPException as e:
            logging.error(f"[Data Deletion Log Error - {guild.id}] {e}")

    async def delete_user_data(self, user: discord.User | discord.Member) -> dict:
        await remove_verified_user(user.id)
        _puzzle_progress.pop(user.id, None)

        removed = 0
        failed: list[str] = []
        for guild in self.bot.guilds:
            member = guild.get_member(user.id)
            if not member:
                continue

            try:
                role_id = (await get_server_settings(guild.id)).get("verified_role")
                role = guild.get_role(role_id) if role_id else None
                if not role or role not in member.roles:
                    continue

                role_removed = False
                try:
                    await member.remove_roles(role, reason="O-SAVS: user requested deletion of their data")
                    role_removed = True
                    removed += 1
                except (discord.Forbidden, discord.HTTPException) as e:
                    logging.warning(f"[Data Deletion - {guild.id}] Could not remove role: {e}")
                    failed.append(guild.name)

                await self.send_deletion_log(guild, member, role_removed)
                await asyncio.sleep(0.5)
            except Exception:
                logging.exception(f"[Data Deletion - {guild.id}] Unexpected error")
                failed.append(guild.name)

        return {"removed": removed, "failed": failed}

    @app_commands.command(name="data-deletion", description="Delete your O-SAVS data and remove your verification from every server")
    async def data_deletion(self, interaction: Interaction):
        user_id = interaction.user.id
        language = language_from_locale(interaction.locale)
        if language is None and interaction.guild_id:
            language = (await get_server_settings(interaction.guild_id)).get("language")

        if await maintenance_blocked(interaction, language):
            return

        if user_id in self._deletions_open:
            return await interaction.response.send_message(
                view=notice(get_text("data_delete_pending", language), language), ephemeral=True
            )

        self._deletions_open.add(user_id)
        handed_off = False
        try:
            banned = await is_banned(user_id)
            if not await get_vrchat_id_from_discord(user_id):
                key = "data_delete_none_banned" if banned else "data_delete_none"
                return await interaction.response.send_message(view=notice(get_text(key, language), language), ephemeral=True)

            servers = await self.servers_with_verified_role(user_id)
            view = DataDeletionView(self, user_id, language, servers, banned)
            await interaction.response.send_message(view=view, ephemeral=True)
            view.message_interaction = interaction
            handed_off = True
        finally:
            if not handed_off:
                self._deletions_open.discard(user_id)

    @app_commands.command(name="setup", description="Interactive setup wizard for configuring O-SAVS in your server")
    @app_commands.default_permissions(administrator=True)
    async def setup_cmd(self, interaction: Interaction):
        await interaction.response.defer(ephemeral=True)

        guild = interaction.guild

        if not guild.me.guild_permissions.manage_roles or not guild.me.guild_permissions.manage_channels:
            return await interaction.followup.send(view=notice("❌ I do not have the **Manage Roles** or **Manage Channels** permissions in this server."), ephemeral=True)

        log_overwrites = {
            guild.default_role: discord.PermissionOverwrite(read_messages=False, send_messages=False, view_channel=False),
            guild.me: discord.PermissionOverwrite(
                read_messages=True,
                send_messages=True,
                embed_links=True,
                attach_files=True,
                view_channel=True
            )
        }

        existing_settings = await get_server_settings(guild.id)
        saved_log_id = existing_settings.get("verification_logs")
        target_log_channel = guild.get_channel(saved_log_id) if saved_log_id else None

        if not isinstance(target_log_channel, discord.TextChannel):
            target_log_channel = discord.utils.get(guild.text_channels, name="verification-logs")

        if target_log_channel:
            try:
                updated_overwrites = target_log_channel.overwrites
                updated_overwrites.update(log_overwrites)
                
                await target_log_channel.edit(
                    overwrites=updated_overwrites,
                    reason="O-SAVS setup: Enforcing strict admin log access"
                )
            except discord.Forbidden:
                return await interaction.followup.send(view=notice(f"⚠️ Found existing {target_log_channel.mention}, but lacked permissions to update access overrides."), ephemeral=True)
        else:
            try:
                target_log_channel = await guild.create_text_channel(
                    name="verification-logs",
                    overwrites=log_overwrites,
                    reason="O-SAVS setup: Dedicated verification log channel created"
                )
            except discord.Forbidden:
                return await interaction.followup.send(view=notice("❌ Missing permissions to create `#verification-logs`. Check my role permissions and try again."), ephemeral=True)

        wizard_view = SetupWizardView(
            self.bot, self, interaction.user, target_log_channel,
            language=existing_settings.get("language") or DEFAULT_LANGUAGE,
            global_bans=existing_settings["global_bans"],
            global_sync=existing_settings["global_sync"]
        )

        try:
            wizard_msg = await target_log_channel.send(view=wizard_view, allowed_mentions=discord.AllowedMentions.none())
            await interaction.followup.send(view=notice(f"✅ {target_log_channel.mention} configured! Please continue setup in {target_log_channel.mention}: {wizard_msg.jump_url}"), ephemeral=True)
        except discord.Forbidden:
            await interaction.followup.send(view=notice(f"❌ Configured {target_log_channel.mention}, but lacked permission to send messages in it."), ephemeral=True)

    @commands.Cog.listener()
    async def on_guild_remove(self, guild: discord.Guild):
        try:
            removed = await delete_server_settings(guild.id)
            if removed:
                logging.info(f"[Guild Remove Log - {guild.id}] Removed settings for {guild.name}")
            else:
                logging.info(f"[Guild Remove Log - {guild.id}] No settings record found to delete for {guild.name}")
        except Exception as e:
            logging.error(f"[Guild Remove Log Error - {guild.id}] {e}")

    @commands.Cog.listener()
    async def on_member_join(self, member: discord.Member):
        if member.bot:
            return

        vrchat_id = await get_vrchat_id_from_discord(member.id)
        if not vrchat_id:
            return

        settings = await get_server_settings(member.guild.id)
        role_id = settings.get("verified_role")
        required_role_id = settings.get("required_role")

        if not role_id or not settings["global_sync"]:
            return

        if settings["global_bans"] and await is_pair_banned(member.id, vrchat_id):
            return

        if required_role_id:
            req_role = member.guild.get_role(required_role_id)
            if req_role and req_role not in member.roles:
                return

        role = member.guild.get_role(role_id)
        if not role or role in member.roles:
            return

        verified = current_moment()
        try:
            await member.add_roles(role, reason="O-SAVS Auto-Role: Existing global verification")
        except (discord.Forbidden, discord.HTTPException) as e:
            logging.error(f"[Member Join Log Error - {member.guild.id}] {e}")
            return

        try:
            await self.send_verify_log(
                guild=member.guild,
                action="User Verified",
                member=member,
                vrchat_id=vrchat_id,
                operator=self.bot.user,
                reason="Auto-assigned role on server join (Global Verification)",
                verified=verified
            )
        except Exception as e:
            logging.error(f"[Member Join Log Error - {member.guild.id}] {e}")

    @commands.Cog.listener()
    async def on_member_update(self, before: discord.Member, after: discord.Member):
        if after.bot:
            return

        added_roles = set(after.roles) - set(before.roles)
        if not added_roles:
            return

        settings = await get_server_settings(after.guild.id)
        required_role_id = settings.get("required_role")
        verified_role_id = settings.get("verified_role")

        if not required_role_id or not verified_role_id or not settings["global_sync"]:
            return

        if any(r.id == required_role_id for r in added_roles):
            vrchat_id = await get_vrchat_id_from_discord(after.id)
            if not vrchat_id:
                return
            if settings["global_bans"] and await is_pair_banned(after.id, vrchat_id):
                return

            verified_role = after.guild.get_role(verified_role_id)
            if not verified_role or verified_role in after.roles:
                return

            verified = current_moment()
            try:
                await after.add_roles(verified_role, reason="O-SAVS Auto-Role: Required role acquired")

                await self.send_verify_log(
                    guild=after.guild,
                    action="User Verified",
                    member=after,
                    vrchat_id=vrchat_id,
                    operator=self.bot.user,
                    reason="Acquired Required Role (Global Verification)",
                    verified=verified
                )
            except (discord.Forbidden, discord.HTTPException) as e:
                logging.error(f"[Member Update Log Error - {after.guild.id}] {e}")

    async def sync_offline_verifications(self):
        await self.bot.wait_until_ready()
        logging.info("[Startup Sync Log] Starting startup verification role sync")

        synced_count = 0
        error_count = 0

        for guild in self.bot.guilds:
            settings = await get_server_settings(guild.id)
            role_id = settings.get("verified_role")
            required_role_id = settings.get("required_role")

            if not role_id or not settings["global_sync"]:
                continue

            role = guild.get_role(role_id)
            req_role = guild.get_role(required_role_id) if required_role_id else None
            bot_member = guild.me
            
            if not role or not bot_member.guild_permissions.manage_roles or role >= bot_member.top_role:
                continue

            verified_map = await get_verified_among([m.id for m in guild.members])
            if not verified_map:
                continue

            for member in guild.members:
                if req_role and req_role not in member.roles:
                    continue

                if member.id in verified_map and role not in member.roles:
                    if settings["global_bans"] and await is_pair_banned(member.id, verified_map[member.id]):
                        continue

                    try:
                        verified = current_moment()
                        await member.add_roles(role, reason="O-SAVS Startup Sync: Granting role to verified user")
                        synced_count += 1
                        
                        await self.send_verify_log(
                            guild=guild,
                            action="User Verified",
                            member=member,
                            vrchat_id=verified_map[member.id],
                            operator=self.bot.user,
                            reason="O-SAVS Startup Sync",
                            verified=verified
                        )
                        
                        await asyncio.sleep(0.5)
                    except (discord.Forbidden, discord.HTTPException) as e:
                        logging.warning(f"[Startup Sync Log Error - {guild.id}] {e}")
                        error_count += 1

        logging.info(f"[Startup Sync Log] Complete! Granted roles to {synced_count} member(s). Errors: {error_count}")

async def setup(bot: commands.Bot):
    await bot.add_cog(Verification(bot))
