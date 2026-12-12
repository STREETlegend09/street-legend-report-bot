
import os
import discord
from discord.ext import commands

TOKEN = os.getenv("DISCORD_TOKEN")
REVIEW_CHANNEL_ID = int(os.getenv("REVIEW_CHANNEL_ID", "0"))

intents = discord.Intents.default()
bot = commands.Bot(command_prefix="!", intents=intents)


class ReportForm(discord.ui.Modal, title="STREET LEGEND REPORT"):
    category = discord.ui.TextInput(
        label="Report Category",
        placeholder="Hacker / Panel Seller / Glitch / Other"
    )
    target = discord.ui.TextInput(
        label="Player, Channel or Page Name"
    )
    details = discord.ui.TextInput(
        label="Describe the Incident",
        style=discord.TextStyle.paragraph,
        max_length=1000
    )
    evidence = discord.ui.TextInput(
        label="Evidence Link",
        placeholder="Screenshot / Video URL"
    )
    extra = discord.ui.TextInput(
        label="Additional Information",
        required=False,
        style=discord.TextStyle.paragraph
    )

    async def on_submit(self, interaction: discord.Interaction):
        channel = bot.get_channel(REVIEW_CHANNEL_ID)

        if channel is None:
            await interaction.response.send_message(
                "Report channel not configured. Contact STAFF.",
                ephemeral=True
            )
            return

        embed = discord.Embed(
            title="NEW REPORT",
            color=discord.Color.orange()
        )
        embed.add_field(name="Category", value=self.category.value, inline=False)
        embed.add_field(name="Target", value=self.target.value, inline=False)
        embed.add_field(name="Details", value=self.details.value, inline=False)
        embed.add_field(name="Evidence", value=self.evidence.value, inline=False)
        embed.add_field(name="Additional Info", value=self.extra.value or "None", inline=False)
        embed.add_field(name="Submitted By", value=interaction.user.mention)

        await channel.send(embed=embed)
        await interaction.response.send_message(
            "Your report has been submitted to STAFF.",
            ephemeral=True
        )


class ReportButton(discord.ui.View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Submit Report",
        style=discord.ButtonStyle.danger,
        custom_id="street_legend_submit_report"
    )
    async def submit(self, interaction: discord.Interaction, button: discord.ui.Button):
        await interaction.response.send_modal(ReportForm())


@bot.event
async def on_ready():
    bot.add_view(ReportButton())
    await bot.tree.sync()
    print(f"Online: {bot.user}")


@bot.tree.command(name="setup_report", description="Create the report submission button")
async def setup_report(interaction: discord.Interaction):
    await interaction.channel.send(
        "## STREET LEGEND – REPORT SUBMISSION\n"
        "Submit genuine reports with clear evidence.",
        view=ReportButton()
    )
    await interaction.response.send_message("Report button created!", ephemeral=True)


if TOKEN:
    bot.run(TOKEN)
  
