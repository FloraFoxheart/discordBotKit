from discord.ext import commands
from discord import FFmpegPCMAudio
from yt_dlp import YoutubeDL
import discord
import KitDatabase
import KitLibrary
import Token
import random
import time
import asyncio
from music_cog import music_cog

#from musicCog import musicCog

#Bot Invite URL: https://discord.com/api/oauth2/authorize?client_id=768222075642970163&permissions=541668670547&scope=bot

#Setup
intents = discord.Intents().all()
client = commands.Bot(command_prefix="!", intents=intents, activity=discord.Game(name=random.choice(KitDatabase.statuses)))
client.remove_command("help")
floraID = 259440211644252160

#Startup message
@client.event
async def on_ready():
    print(f'Hey mom! I just launched as {client.user}! \\^w^/')


#Message Events
@client.event
async def on_message(message):
    await client.process_commands(message)
    chars = 0

    text = message.content

    for character in text:
        chars = chars + 1

    if message.author == client.user:
        return
    
    if chars > 1500:
        await message.channel.send("That's too long! I'm not reading that...")

    if any(word in text.lower() for word in KitDatabase.uwu):
        KitLibrary.modFileInt(message.author.id, KitDatabase.statsLines["uwu"], 1)

    if any(word in text.lower() for word in KitDatabase.womp):
        KitLibrary.modFileInt(message.author.id, KitDatabase.statsLines["womp"], 1)

    if any(word in text.lower() for word in KitDatabase.cuteWords):
        if not text.startswith("!"):
            await message.channel.send((random.choice(KitDatabase.cuteComs)).format(message))
    
    if any(word in text.lower() for word in ["fish"]):
        if not text.startswith("!"):
            await message.channel.send((random.choice(KitDatabase.fishGifs)).format(message))
        
    #if any(word.lower() in message.content for word in KitDatabase.gayWords):
    #    await message.channel.send((random.choice(KitDatabase.gayComs)).format(message))

    if text.lower().startswith("who's cuter") or text.lower().startswith("who is cuter") or text.lower().startswith("whos cuter"):
        await message.channel.send("Flora is definitely the cutest of Nya'll!")



#Commands
@client.command()
async def funfact(ctx):
    await ctx.send(f"Here's a fun fact! \n" + random.choice(KitDatabase.funFacts))

@client.command()
async def ping(ctx):
    await ctx.send(f"Hai! I have a latency of {round(client.latency * 1000)}ms!")

@client.command()
async def hello(ctx):
    await ctx.send(f"Hiya, {ctx.author.mention}! Sending you love! <3")

@client.command()
async def choice(ctx, *args):
    if len(args) == 0:
        await ctx.send("I can't make a choice if you don't give me choices! Please give me some with !choice choice1 choice2 for example ^w^")
    else:
        await ctx.send("Hmmm, I think I'm gonna pick... " + random.choice(args) + "!")

@client.command()
async def help(ctx, *args):
    if len(args) == 0:
        await ctx.send("""Here are all the commands I have! 
    -help
    -ping
    -hello
    -funfact
    -choice
    -sendDm
    -stats
    -join
    -leave
    -play
    -pause
    -resume
    -skip
    -dice
    -shop
    -trans
You can get more info about them by typing !help [command_name]""")
    else:
        arg = args[0].lower()
        if arg in KitDatabase.commands:
            await ctx.send(KitDatabase.commands[arg])

@client.command()
async def sendDm(ctx):
    await ctx.author.send("UwU")

@client.command()
async def stats(ctx, *args):
    KitLibrary.assertExist(ctx.author.id)
    lines = KitLibrary.getLines(KitLibrary.UserToPath(ctx.author.id))

    #Donne stat en fonction de arg
    if len(args) == 0:
        await ctx.send("Here are all your stats Nyan!\nTimes UwU'd: " + lines[0] + "Times womped: " + lines[3] + "Times fucked up in Payday: " + lines[1] + "Number of Vixxy Coins: " + lines[2])
    else:
        arg = args[0].lower()
        if arg in KitDatabase.statsLines:
            await ctx.send(KitDatabase.statsMsg[arg] + lines[KitDatabase.statsLines[arg]])

@client.command()
async def payday(ctx, arg):
    if int(ctx.author.id) == floraID:
        KitLibrary.modFileInt(arg[2:20], KitDatabase.statsLines["payday"], 1)
        await ctx.send("Added one fuckup for " + arg)
    else:
        await ctx.send("Sorry ^^' Only Foxhearts can use this command!")

@client.command()
async def vixxycoin(ctx, arg):
    for user_mentioned in ctx.message.mentions:
        if ctx.author.id == floraID:
            KitLibrary.modFileInt(str(user_mentioned.id), KitDatabase.statsLines["vixxycoin"], 1)
            await ctx.send("Congrats on earning a Vixxy Coin " + arg + "!!")
        else:
            await ctx.send("Sorry ^^' Only Foxhearts can use this command!")

@client.command()
async def dice(ctx, *args):
    if len(args) == 0:
        await ctx.send("You must enter the number of sides the die has nerd!")
    elif len(args) == 1:
        roll = random.randint(1, int(args[0]))
        await ctx.send("I rolled... " + str(roll) + "!")
    else:
        text = ""
        total = 0
        for i in range(int(args[1])):
            roll = random.randint(1, int(args[0]))
            if len(args) == 3:
                roll += int(args[2])
                if roll < 0:
                    roll = 0
            total += roll
            text += (str(roll))
            if i != int(args[1]) - 1:
                text += ", "
        await ctx.send("Here is everything I rolled: " + text + "\nFor a total of " + str(total) + "!")

#SHOP STUFF
@client.command()
async def shop(ctx):
    await ctx.send(KitDatabase.shopDescriptor)

@client.command()
async def buy(ctx, *args):
    wantedItem = args[0].lower()
    try:
        price = KitDatabase.shopPrices[wantedItem]
    except KeyError:
        await ctx.send("So, we don't really offer that")

    canBuy = KitLibrary.assertMoney(ctx.author.id, price)
    if canBuy:
        KitLibrary.transaction(str(ctx.author.id), "BANK", price)
        ##ADDITEM
    else:
        await ctx.send("Lmao you're poor")

@client.command()
async def trans(ctx, *args):
    try: 
        amount = int(args[0])
    except:
        await ctx.send(f"Sorry {ctx.author.mention}, this isn't working. Either that's not a natural number or you entered it wrong. (\nTry like this: !trans 100 @friend)")
        
    try:
        int(ctx.message.mentions[0].id) #Checks if user mentioned
        if amount >= 0:
            if amount == 0:
                await ctx.send(f"Wuh? Okay... Sure I guess... You sent nothing to {ctx.message.mentions[0].mention}")
            else:
                userMoney = KitLibrary.userMoney(ctx.author.id)
                if userMoney < amount:
                    await ctx.send(f"Hey! Erm dunno how to break this to you buddy but you're {amount - userMoney} coins short :/")
                else:
                    KitLibrary.transaction(str(ctx.author.id), str(ctx.message.mentions[0].id), amount)
                    await ctx.send(f"And... Done! {ctx.message.mentions[0].mention} is now {amount} coins richer thanks to {ctx.author.mention}!")
        else:
            await ctx.send("Huh..? Wuh? Are you trying to print money?")
    except:
        await ctx.send("You have to mention a recipient dork!")

""" @client.command()
async def join(ctx):
    if(ctx.author.voice):
        channel = ctx.message.author.voice.channel
        await channel.connect()
        await ctx.send("Coming!")
    else:
        await ctx.send("Sorry friend! You don't appear to be in a VC...") """

""" @client.command()
async def leave(ctx):
    if(ctx.voice_client):
        await ctx.guild.voice_client.disconnect()
        await ctx.send("Talk to you later!")
    else:
        await ctx.send("I can't leave a VC I'm not in!") """

# @client.command()
# async def play(ctx, *args):
#     query = " ".join(args)

#     #joins the vc
#     if(ctx.author.voice):
#         if(ctx.voice_client):
#             pass
#         else:
#             channel = ctx.message.author.voice.channel
#             await channel.connect()

#         #targets the vc
#         voice = ctx.guild.voice_client
#         song = KitLibrary.searchYt(query)
        
#         if type(song) == type(True):
#             await ctx.send("```Could not download the song. Incorrect format try another keyword. This could be due to playlist or a livestream format.```")
#         else:
#             #checks wether to put the song in queue or play it directly
#             if voice.is_playing():
#                 #QUEUE
#                 guildID = ctx.message.guild.id

#                 #checks if the queue exists or not
#                 if guildID in KitDatabase.queues:
#                     KitDatabase.queues[guildID].append(song['source'])
#                 else:
#                     KitDatabase.queues[guildID] = [song['source']]
#                 await ctx.send(f"I added '{song['title']}' to the queue!")
#             else:
#                 #PLAY
#                 guildID = ctx.message.guild.id
#                 if guildID not in KitDatabase.queues:
#                     KitDatabase.queues[guildID] = []

#                 loop = asyncio.get_event_loop()
#                 data = await loop.run_in_executor(None, lambda: YoutubeDL({'format': 'bestaudio/best'}).extract_info(song['source'], download=False))
#                 songToPlay = data['url']
#                 voice.play(discord.FFmpegPCMAudio(songToPlay, executable= "ffmpeg.exe", **{'options': '-vn'}), after=lambda e: KitLibrary.checkSongQueue(ctx, ctx.message.guild.id)) 
#                 await ctx.send(f"Singing '{song['title']}' right now!")
#     else:
#         await ctx.send("Sorry friend! You don't appear to be in a VC...")

# @client.command()
# async def pause(ctx):
#     voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
#     if voice.is_playing():
#         voice.pause()
#         await ctx.send("Okay, I'm stoping for now")
#     else:
#         await ctx.send("I'm not singing anything tho...")

# @client.command()
# async def resume(ctx):
#     voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
#     if voice.is_paused():
#         voice.resume()
#         await ctx.send("Continuing my song now!")
#     else:
#         await ctx.send("I didn't pause my singing...")

# @client.command()
# async def stop(ctx):
#     voice = discord.utils.get(client.voice_clients, guild=ctx.guild)
#     guildID = ctx.message.guild.id

#     #checks if the queue exists or not
#     if guildID in KitDatabase.queues:
#         voice.stop()
#     voice.stop()

# @client.command()
# async def skip(ctx):
#     #checks if currently in a vc/playing anything
#     if(ctx.author.voice):
#         voice = ctx.guild.voice_client
#         guildID = ctx.message.guild.id
#         if voice.is_playing() or voice.is_paused():
#             if guildID in KitDatabase.queues:
#                 voice.pause()
#                 await KitLibrary.checkSongQueue(ctx, ctx.message.guild.id)
#             else:
#                 await ctx.send("There's nothing in the queue tho")
#         else:
#             await ctx.send("I wasn't even singing ;-;")
#     else:
#         await ctx.send("Sorry friend! You don't appear to be in a VC...")

#TODO
#@client.command()
#async def clear(ctx, *args):

#@client.command()
#async def remove(ctx, *args):

#Running
#client.run(Token.TOKEN)

async def main():
    async with client:
        await client.add_cog(music_cog(client))
        await client.start(Token.TOKEN)

asyncio.run(main())