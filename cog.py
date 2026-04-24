from datetime import timedelta

import discord
from discord.commands import SlashCommandGroup
from discord.ext import commands

CONFIG_NOT_INITIALIZED_MESSAGE = (
    'Сервер ещё не настроен. Владелец сервера может выполнить `/service initserver`.'
)


class Mod(commands.Cog):
    mod = SlashCommandGroup('mod', 'Команды модерации')

    def __init__(self, bot):
        self.bot = bot
        self.services = getattr(bot, 'r4_services', None)
        if self.services is None:
            raise RuntimeError('R4Bot runtime services are not available on bot.r4_services')

    def get_server_data(self, guild_id: int):
        return self.services.config.get_servers_data().get(str(guild_id))

    @mod.command(description='Забанить аутягу')
    @discord.default_permissions(ban_members=True)
    @discord.guild_only()
    async def ban(self, ctx, member: discord.Member, reason=None):
        server_data = self.get_server_data(ctx.guild.id)
        if not server_data:
            await ctx.respond(CONFIG_NOT_INITIALIZED_MESSAGE, ephemeral=True)
            return

        await ctx.defer()

        embed = discord.Embed(
            description=f'<@{member.id}>, пошёл нахуй из интернета.\n**Бан по причине**: {reason}.',
            color=int(server_data.get('accent_color'), 16),
        )

        try:
            try:
                await member.send(embed=embed)
            except Exception:
                pass

            await member.ban(reason=f'{ctx.author.display_name}: {reason}')
            await ctx.respond(embed=embed)
        except discord.errors.Forbidden:
            await ctx.respond(
                f'У вас нет прав на бан пользователя. Для бана обратитесь к <@&{server_data.get("mod_role_id")}>.',
                ephemeral=True,
            )

    @mod.command(description='Забанить аутягу по ID')
    @discord.default_permissions(ban_members=True)
    @discord.guild_only()
    async def banid(self, ctx, identificator, reason):
        server_data = self.get_server_data(ctx.guild.id)
        if not server_data:
            await ctx.respond(CONFIG_NOT_INITIALIZED_MESSAGE, ephemeral=True)
            return

        await ctx.defer()

        member = await self.bot.fetch_user(identificator)
        try:
            await ctx.guild.ban(member, reason=f'{ctx.author.display_name}: {reason}')
            embed = discord.Embed(
                description=f'<@{identificator}>, пошёл нахуй из интернета.\n**Бан по причине**: {reason}.',
                color=int(server_data.get('accent_color'), 16),
            )
            await ctx.respond(embed=embed)
        except discord.errors.Forbidden:
            await ctx.respond(
                f'У вас нет прав на бан пользователя. Для бана обратитесь к <@&{server_data.get("mod_role_id")}>.',
                ephemeral=True,
            )

    @mod.command(description='Кикнуть аутягу')
    @discord.default_permissions(kick_members=True)
    @discord.guild_only()
    async def kick(self, ctx, member: discord.Member, reason):
        server_data = self.get_server_data(ctx.guild.id)
        if not server_data:
            await ctx.respond(CONFIG_NOT_INITIALIZED_MESSAGE, ephemeral=True)
            return

        await ctx.defer()

        try:
            await member.kick(reason=f'{ctx.author}: {reason}')
            embed = discord.Embed(
                description=f'<@{member.id}>, пошёл нахуй из интернета.\n**Кик по причине**: {reason}.',
                color=int(server_data.get('accent_color'), 16),
            )
            await ctx.respond(embed=embed)
        except discord.errors.Forbidden:
            await ctx.respond(
                f'У вас нет прав на кик пользователя. Для кика обратитесь к <@&{server_data.get("mod_role_id")}>.',
                ephemeral=True,
            )

    @mod.command(description='Замьютить аутягу')
    @discord.default_permissions(mute_members=True)
    @discord.guild_only()
    async def timeout(
        self,
        ctx,
        member: discord.Member,
        reason,
        days: discord.Option(int, max_value=27, default=0, required=False),
        hours: discord.Option(int, max_value=23, default=0, required=False),
        minutes: discord.Option(int, max_value=59, default=0, required=False),
        seconds: discord.Option(int, max_value=59, default=0, required=False),
    ):
        server_data = self.get_server_data(ctx.guild.id)
        if not server_data:
            await ctx.respond(CONFIG_NOT_INITIALIZED_MESSAGE, ephemeral=True)
            return

        await ctx.defer()

        try:
            duration = timedelta(days=days, hours=hours, minutes=minutes, seconds=seconds)
            if duration.total_seconds() != 0:
                await member.timeout_for(duration, reason=f'{ctx.author}: {reason}')
                embed = discord.Embed(
                    description=(
                        f'<@{member.id}> в тайм-ауте на {days} дней {hours} часов '
                        f'{minutes} минут {seconds} секунд.\nПричина: {reason}.'
                    ),
                    color=int(server_data.get('accent_color'), 16),
                )
                await ctx.respond(embed=embed)
            else:
                await ctx.respond(
                    'Вы не можете отправить пользователя в тайм-аут без определения срока!',
                    ephemeral=True,
                )
        except discord.errors.Forbidden:
            await ctx.respond(
                f'У вас нет прав на мьют пользователя. Для выдачи тайм-аута обратитесь к <@&{server_data.get("mod_role_id")}>.',
                ephemeral=True,
            )



def setup(bot):
    bot.add_cog(Mod(bot))
