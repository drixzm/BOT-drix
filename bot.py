import discord
from discord.ext import commands
from discord import ui

# --- CONFIGURAÇÕES ---
TOKEN = "MTQ0MzQ3NjUwODIzNTc5NjU0MQ.GUod4l.REJu9fKm1Bhp5dUmH_P3ejVuwdyPKFBl4A4p1A"

intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='!', intents=intents, help_command=None) # Removemos o help padrão

# --- INTERFACE DE PUNIÇÕES (SUA VIEW ADAPTADA) ---
class PunicoesView(discord.ui.View):
    def __init__(self, guild: discord.Guild):
        super().__init__(timeout=None)
        self.guild = guild

    @discord.ui.button(label="Botão teste", style=discord.ButtonStyle.blurple)
    async def botao_teste(self, interaction: discord.Interaction, button: discord.ui.Button):
        # Resposta que apenas quem clicou consegue ver
        await interaction.response.send_message(f"O sistema de punições para {self.guild.name} está funcionando!", ephemeral=True)

# --- COMANDOS ---

@bot.event
async def on_ready():
    print(f'✅ BOT ONLINE: {bot.user.name}')
    print('Digite !help no Discord para ver os comandos.')

@bot.command()
async def punicao(ctx):
    """Ativa o painel de punições que você enviou"""
    embed = discord.Embed(
        title="Painel de Gestão",
        description="**Texto exemplo**\n\nEsse é um componente teste de punições.",
        color=0xff0000 # Cor vermelha que você definiu
    )
    
    if ctx.guild.icon:
        embed.set_thumbnail(url=ctx.guild.icon.url)
    
    # Enviamos a mensagem com a "View" que contém o botão
    await ctx.send(embed=embed, view=PunicoesView(ctx.guild))

@bot.command()
async def help(ctx):
    """Mostra a lista de comandos disponíveis"""
    embed = discord.Embed(
        title="📚 Ajuda - Comandos do Bot",
        description="Aqui estão os comandos disponíveis para uso:",
        color=discord.Color.blue()
    )
    embed.add_field(name="`!punicao`", value="Abre o painel visual de punições com botões.", inline=False)
    embed.add_field(name="`!ping`", value="Verifica a latência do bot.", inline=False)
    embed.add_field(name="`!limpar [número]`", value="Apaga mensagens do chat.", inline=False)
    
    embed.set_footer(text="Bot Drix - Sistema de Testes")
    await ctx.send(embed=embed)

@bot.command()
async def ping(ctx):
    await ctx.send(f'🏓 Pong! {round(bot.latency * 1000)}ms')

@bot.command()
@commands.has_permissions(manage_messages=True)
async def limpar(ctx, amount: int = 5):
    await ctx.channel.purge(limit=amount + 1)
    await ctx.send(f'🧹 {amount} mensagens limpas!', delete_after=3)

# Rodar o bot
bot.run(TOKEN)
