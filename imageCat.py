import discord
import requests
import json

def get_cat():
    url = "https://api.thecatapi.com/v1/images/search?size=med&mime_types=jpg&format=json&has_breeds=true&order=RANDOM&page=0&limit=1"
    response = requests.get(url)
    data = response.json()

    return data[0]['url']

async def cat(message):
    image_url = get_cat()
    await message.send(image_url)
