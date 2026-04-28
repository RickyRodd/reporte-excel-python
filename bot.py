import telebot
from datetime import datetime
from dotenv import load_dotenv
import os

load_dotenv()
TOKEN = os.getenv("TOKEN")
bot = telebot.TeleBot(TOKEN)

@bot.message_handler(commands=["start"])
def bienvenida(message):
    bot.reply_to(message, "Hola! Soy tu bot 🤖\nComandos disponibles:\n/hora - Ver la hora actual\n/saludo - Recibir un saludo\n/propina - Calcular propina")

@bot.message_handler(commands=["hora"])
def dar_hora(message):
    ahora = datetime.now().strftime("%H:%M:%S")
    bot.reply_to(message, "La hora actual es: " + ahora)

@bot.message_handler(commands=["saludo"])
def saludar(message):
    nombre = message.from_user.first_name
    bot.reply_to(message, "Hola " + nombre + "! Que tengas un buen día 👋")

@bot.message_handler(commands=["propina"])
def calcular_propina(message):
    bot.reply_to(message, "¿Cuánto fue la cuenta? Escribe solo el número.")

@bot.message_handler(func=lambda message: message.text.isdigit())
def responder_propina(message):
    cuenta = int(message.text)
    propina_10 = cuenta * 0.10
    propina_15 = cuenta * 0.15
    propina_20 = cuenta * 0.20
    respuesta = (
        "Propinas sugeridas:\n"
        "10% = $" + str(int(propina_10)) + "\n"
        "15% = $" + str(int(propina_15)) + "\n"
        "20% = $" + str(int(propina_20))
    )
    bot.reply_to(message, respuesta)

@bot.message_handler(func=lambda message: True)
def responder(message):
    bot.reply_to(message, "No entiendo ese mensaje. Usa /start para ver los comandos disponibles.")

bot.polling()