import yt_dlp
import asyncio
import discord

YDL_OPTIONS = {"format" : "bestaudio", "noplaylist" : "True"}
FFMPEG_OPTIONS = {
    'before_options': '-reconnect 1 -reconnect_streamed 1 -reconnect_delay_max 5',
    'options': '-vn'
}

async def play(message, search):
    if not message.author.voice: 
        await message.send("Please join the voice channel!")

    channel = message.author.voice.channel
    vc = await channel.connect()

    with yt_dlp.YoutubeDL(YDL_OPTIONS) as ydl:
        try:
            info = ydl.extract_info(f"ytsearch:{search}", download=False)['entries'][0]
            url2 = info['url']
        except:
            await message.send(f"Cannot find the {search}.")

        source = await discord.FFmpegOpusAudio.from_probe(url2, **FFMPEG_OPTIONS)
        if vc.is_playing:
            vc.stop()

        vc.play(source)
    await message.send(f"Now playing: {info.get("title")}")

async def stop(message):
    await message.voice_client.disconnect()

