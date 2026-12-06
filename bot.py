import discord
from discord.ext import commands
import requests
import pyttsx3
import deepl
import os
from dotenv import load_dotenv

load_dotenv()   

DISCORD_TOKEN = os.getenv("DISCORD_TOKEN")
API_TRADUCTOR = os.getenv("API_TRADUCTOR")

intents = discord.Intents.default()
intents.message_content = True

bot = commands.Bot(command_prefix = "!", intents=intents)

@bot.command()
async def inicio(ctx):
    await ctx.send("Hola, bienvenido a mi servidor!")

@bot.command()
async def suma(ctx, num1:int, num2:int):
    resultado = num1 + num2
    await ctx.send(f"El resultado de la suma es: {resultado}")

@bot.command()
async def resta(ctx, num1:int, num2:int):
    resultado = num1 - num2
    await ctx.send(f"El resultado de la resta es: {resultado}")

@bot.command()
async def multi(ctx, num1:int, num2:int):
    resultado = num1 * num2
    await ctx.send(f"El resultado de la multiplicación es: {resultado}")

@bot.command()
async def div(ctx, num1:int, num2:int):
    if num2 == 0:
        await ctx.send("No podemos hacer esa operación")
    else:
        resultado = num1 / num2
        await ctx.send(f"El resultado de la división es: {resultado}")

@bot.command()
async def clima(ctx,*, ciudad : str):
    url =  f"https://wttr.in/{ciudad}?format= Clima: %C + Temperatura : %t + Humedad : %h + Viento : %w + Sensación : %f"
    response = requests.get(url)

    if response.status_code == 200:
        await ctx.send(response.text)
        speak(response.text)
    else:
        await ctx.send("No te dimos permiso!")

@bot.command()
async def dato(ctx):
    url =  "https://uselessfacts.jsph.pl/random.json"
    response = requests.get(url)

    if response.status_code == 200:
        client = deepl.DeepLClient(API_TRADUCTOR)
        texto = response.json()["text"]
        result = client.translate_text(texto, target_lang="ES-419")
        await ctx.send(result.text)
        speak(result.text)
    else:
        await ctx.send("No te dimos permiso!")

def speak(texto):
    engine = pyttsx3.init()
    engine.say(texto)
    engine.runAndWait()


bot.run(DISCORD_TOKEN)