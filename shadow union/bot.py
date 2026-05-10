import discord
from discord.ui import View

intents = discord.Intents.default()
intents.members = True

client = discord.Client(intents=intents)

# ================= BOUTON RÈGLEMENT =================

class ReglementView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="J'accepte le règlement",
        style=discord.ButtonStyle.blurple,
        emoji="✅",
        custom_id="accept_rules_button"
    )
    async def accept_rules(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        role = interaction.guild.get_role(1502004552973549678)

        if role:

            await interaction.user.add_roles(role)

            await interaction.response.send_message(
                "💜 Tu as accepté le règlement et reçu le rôle @👁️ Visiteur",
                ephemeral=True
            )

        else:

            await interaction.response.send_message(
                "❌ Le rôle est introuvable.",
                ephemeral=True
            )

# ================= RECRUTEMENT =================

class RecrutementView(View):
    def __init__(self):
        super().__init__(timeout=None)

    @discord.ui.button(
        label="Rejoindre",
        style=discord.ButtonStyle.secondary,
        emoji="🐺",
        custom_id="recrutement_button"
    )
    async def rejoindre(
        self,
        interaction: discord.Interaction,
        button: discord.ui.Button
    ):

        guild = interaction.guild

        category = guild.get_channel(1503064441665884321)

        ticket_number = len([
            c for c in guild.channels
            if "ticket-" in c.name
        ]) + 1

        channel = await guild.create_text_channel(
            name=f"ticket-{ticket_number}",
            category=category
        )

        await channel.set_permissions(
            guild.default_role,
            read_messages=False
        )

        await channel.set_permissions(
            interaction.user,
            read_messages=True,
            send_messages=True
        )

        embed = discord.Embed(
            title="🐺・Recrutement Shadow Union",
            description=(
                "Bienvenue dans le ticket de recrutement Shadow Union 🟪\n\n"

                "Merci de répondre sérieusement aux questions ci-dessous afin que le staff puisse étudier votre candidature.\n\n"

                "━━━━━━━━━━━━━━━━━━\n\n"

                "📌 Informations demandées :\n\n"

                "➜ Âge\n"
                "➜ Pseudo Discord\n"
                "➜ Nom RP\n"
                "➜ Expérience dans les organisations/gangs\n"
                "➜ Motivations pour rejoindre Shadow Union\n"
                "➜ Vos qualités / défauts\n"
                "➜ Disponibilités\n\n"

                "━━━━━━━━━━━━━━━━━━\n\n"

                "⚠️ Toute candidature troll, incomplète ou non sérieuse sera refusée automatiquement.\n\n"

                "🟪 Un des chefs de l'OC prendra votre ticket en charge dès que possible."
            ),
            color=0x8A2BE2
        )

        embed.set_image(
            url="https://cdn.discordapp.com/attachments/1426886339567030363/1503063939704029354/rej.png?ex=6a01fce0&is=6a00ab60&hm=2498b6ac221e68bdd0378addaf99ef77c609e5dc606be4123e2be051b0d59826&"
        )

        await channel.send(
            content=f"{interaction.user.mention}",
            embed=embed
        )

        await interaction.response.send_message(
            f"✅ Ton ticket a été créé : {channel.mention}",
            ephemeral=True
        )

# ================= READY =================

@client.event
async def on_ready():

    print("🌑 Shadow Union est connecté !")

    await client.change_presence(
        activity=discord.Activity(
            type=discord.ActivityType.watching,
            name="Surveille Los Santos 🐺"
        )
    )

    client.add_view(ReglementView())
    client.add_view(RecrutementView())

    # ================= SALON RECRUTEMENT =================

    for guild in client.guilds:

        recrutement_channel = discord.utils.get(
            guild.channels,
            name="『🐺』𝐍𝐨𝐮𝐬-𝐑𝐞𝐣𝐨𝐢𝐧𝐝𝐫𝐞"
        )

        if recrutement_channel:

            recrutement_embed = discord.Embed(
                title="🐺・Recrutement Shadow Union",
                description=(
                    "La ⬛ 𝗦𝗵𝗮𝗱𝗼𝘄 𝗨𝗻𝗶𝗼𝗻 🟪 ouvre ses portes.\n\n"
                    "Appuie sur le bouton ci-dessous pour envoyer ta candidature et rejoindre l'organisation."
                ),
                color=0x8A2BE2
            )

            recrutement_embed.set_image(
                url="https://cdn.discordapp.com/attachments/1426886339567030363/1503063939704029354/rej.png?ex=6a01fce0&is=6a00ab60&hm=2498b6ac221e68bdd0378addaf99ef77c609e5dc606be4123e2be051b0d59826&"
            )

            await recrutement_channel.send(
                embed=recrutement_embed,
                view=RecrutementView()
            )

    # ================= RÈGLEMENT DISCORD =================

    for guild in client.guilds:

        rules_channel = discord.utils.get(
            guild.channels,
            name="『📜』règles-discord"
        )

        if rules_channel:

            image_embed = discord.Embed(
                color=0x8A2BE2
            )

            image_embed.set_image(
                url="https://cdn.discordapp.com/attachments/1426886339567030363/1503057165156618312/reglement.png?ex=6a01f691&is=6a00a511&hm=cce9592808909a47f26c798cf2fd1a76146c43e46aa1e14734689aafc89e1ef7&"
            )

            await rules_channel.send(embed=image_embed)

            embed = discord.Embed(
                title="🐺 𝗦𝗵𝗮𝗱𝗼𝘄 𝗨𝗻𝗶𝗼𝗻 🟪",
                description=(
                    "📜・RÈGLEMENT DISCORD\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "**🟣 1・Respect**\n\n"
                    "➜ Respect obligatoire envers tous les membres\n"
                    "➜ Insultes, harcèlement et discrimination interdits\n"
                    "➜ Aucun conflit inutile dans les salons\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "**⚫ 2・Spam**\n\n"
                    "➜ Flood et spam interdits\n"
                    "➜ Pas d’abus de majuscules\n"
                    "➜ Évitez le spam d’emojis et de mentions\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "**🟣 3・Contenu**\n\n"
                    "➜ Contenu NSFW / gore interdit\n"
                    "➜ Aucun contenu illégal ou choquant\n"
                    "➜ Respect des règles Discord obligatoire\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "**⚫ 4・Publicité**\n\n"
                    "➜ Publicité interdite sans autorisation\n"
                    "➜ MP pub interdit\n"
                    "➜ Aucun lien suspect ou scam\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "**🟣 5・Salons**\n\n"
                    "➜ Utilisez les bons salons\n"
                    "➜ Respectez les sujets des channels\n"
                    "➜ Évitez le hors sujet\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "**⚫ 6・Vocal**\n\n"
                    "➜ Pas de bruit parasite ou soundboard abusif\n"
                    "➜ Micro correct demandé\n"
                    "➜ Respectez les personnes en vocal\n\n"

                    "━━━━━━━━━━━━━━━━━━\n\n"

                    "💜 Merci de respecter le serveur et sa communauté."
                ),
                color=0x8A2BE2
            )

            embed.set_footer(text="🐺 Shadow Union")

            await rules_channel.send(
                embed=embed,
                view=ReglementView()
            )

            print("✅ Règlement envoyé")

# ================= NOUVEAU MEMBRE =================

@client.event
async def on_member_join(member):

    guild = member.guild

    welcome_channel = discord.utils.get(
        guild.channels,
        name="『🌞』accueil"
    )

    if welcome_channel:

        embed = discord.Embed(
            title="🌑 SHADOW UNION",
            description=f"**Bienvenue à la nouvelle recrue**\n\n{member.mention}",
            color=0x8A2BE2
        )

        embed.add_field(
            name="Organisation",
            value="**Shadow Union**",
            inline=True
        )

        embed.add_field(
            name="Statut",
            value="**Recrue**",
            inline=True
        )

        embed.set_thumbnail(
            url=member.display_avatar.url
        )

        embed.set_image(
            url="https://cdn.discordapp.com/attachments/1426886339567030363/1503052373990576178/bienvenue.png"
        )

        await welcome_channel.send(embed=embed)

# ================= TOKEN =================
TOKEN = "MTUwMzA0MDYxOTYzODE2NTUxNA.GOoPSz.XaCQzZ1cJRRKeC1tHgoMvSCeB0Q_pNRP1yJmHs"
client.run(TOKEN)