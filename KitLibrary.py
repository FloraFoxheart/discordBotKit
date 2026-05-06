from discord import FFmpegPCMAudio
import discord
import os
import KitDatabase
from yt_dlp import YoutubeDL
from youtubesearchpython import VideosSearch
import asyncio

USER_REGISTRY_PATH = "C:/Users/flora/Desktop/Coding/Kit/Database/UserRegistry.txt"

def assertExist(userId):
    try:
        userPath = UserToPath(userId)
        if os.path.isfile(userPath):
            pass
        else:
            addLine(USER_REGISTRY_PATH, userId)
            with open(userPath, "w") as file:
                nbZeros = len(KitDatabase.statsLines)
                file.write("0\n" * nbZeros)
    except Exception as e:
        print(f"Mom? I ran into a problem asserting {userId} exists...\nHere's the error: " + str(e))

#Takes the user, the line to mod and the number to mod with
def modFileInt(userId, lineNb, adder):
    try:
        path = UserToPath(userId)
        print("I'm trying to modify the file of user " + str(userId) + "...")
        assertExist(userId)
        storedFile = getLines(path)

        #Modify File
        file = open(path, "w")
        storedFile[lineNb] = str(int(storedFile[lineNb].strip()) + adder) + "\n"

        #Restore File
        file.writelines(storedFile)
        file.close()
    except Exception as e:
        print(f"Mom? I ran into a problem modifying {userId}'s file...\nHere's the error: " + str(e))

def UserToPath(userId):
    return "C:/Users/flora/Desktop/Coding/Kit/Database/UserData/" + str(userId) + ".txt"

#Use when adding a new stat
def updateAllUserFiles(content):
    storedFile = getLines(USER_REGISTRY_PATH)
    for line in storedFile:
        path = UserToPath(line.strip())
        addLine(path, content)

def addLine(filePath, content):
    try:
        file = open(filePath, "a")
        file.write(str(content) + "\n")
        file.close()
    except Exception as e:
        print(f"Mom? I ran into a problem adding a line in this file: {filePath}. Can you help me?\nHere's the error: " + str(e))

def getLines(path):
    try:
        file = open(path, "r")
        storedFile = file.readlines()
        file.close()
        return storedFile
    except Exception as e:
        print(f"Mom? I ran into a problem reading this file: {path}. Please, can you help me?\nHere's the error: " + str(e))

#SHOP SHIT
def assertMoney(userId, requiredCoins):
    assertExist(userId)
    coins = getLines(UserToPath(userId))[2]
    if int(coins) < int(requiredCoins):
        return False
    else:
        return True

def userMoney(userId):
    try:
        assertExist(userId)
        coins = getLines(UserToPath(userId))[2]
        return int(coins)
    except Exception as e:
        print(f"Mom? I ran into a problem retrieving the money of {userId}...\nHere's the error: " + str(e))

def transaction(senderId, receiverId, amount):
    try:
        modFileInt(senderId, KitDatabase.statsLines["vixxycoin"], -amount)
        if receiverId != "BANK":
            modFileInt(receiverId, KitDatabase.statsLines["vixxycoin"], amount)
    except Exception as e:
        print(f"Mom? I ran into a problem with a transaction between {senderId} and {receiverId}...\nHere's the error: " + str(e))






#SONG FONCTIONS
def songToPath(song):
    return "C:/Users/flora/Desktop/Coding/Kit/songs/" + song + ".mp3"

async def checkSongQueue(ctx, id):
    if len(KitDatabase.queues[id]) > 0:
        voice = ctx.guild.voice_client
        source = KitDatabase.queues[id].pop(0)
        loop = asyncio.get_event_loop()
        data = await loop.run_in_executor(None, lambda: YoutubeDL({'format': 'bestaudio/best'}).extract_info(source, download=False))
        songToPlay = data['url']
        voice.play(discord.FFmpegPCMAudio(songToPlay, executable= "ffmpeg.exe", **{'options': '-vn'}), after=lambda e: checkSongQueue(ctx, ctx.message.guild.id))

def searchYt(item):
    if item.startswith("https://"):
        title = YoutubeDL({'format': 'bestaudio/best'}).extract_info(item, download=False)["title"]
        return{'source':item, 'title':title}
    search = VideosSearch(item, limit=1)
    return{'source':search.result()["result"][0]["link"], 'title':search.result()["result"][0]["title"]}