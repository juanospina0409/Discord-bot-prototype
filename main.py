import discord
from discord.ext import commands
import my_secrets


intents = discord.Intents.default()
intents.message_content = True
bot = commands.Bot(command_prefix='$', intents=intents)

@bot.command()
async def test(ctx, *args: str):
    responses = ' '.join(args)
    if not responses:
        await ctx.send('No arguments provided .|.')
        return
    await ctx.send(f'{responses} - {ctx.author.name}')

# --- Slash command example ---
@bot.tree.command(name="hello", description="Say hello!")
async def hello(interaction: discord.Interaction):
    await interaction.response.send_message(f"Hello, {interaction.user.mention}! 👋👋")

@bot.event
async def on_ready():
    print(f'Logged in as {bot.user.name} - {bot.user.id}')
    try:
        synced = await bot.tree.sync()
        print(f"Synced {len(synced)} slash commands.")
    except Exception as e:
        print(f"Error syncing commands: {e}")

@bot.event
async def on_command_error(ctx, error):
    await ctx.send(f'Error: {error}')

bot.run(my_secrets.TOKEN)