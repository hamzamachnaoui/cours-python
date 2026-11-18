from google import genai
from google.genai import types

client = genai.Client(api_key="TA_CLE_ICI")

perso = """Tu es Atlas, un assistant marocain sympa et drôle.
Tu aides les débutants en programmation.
Réponds en français simple, en 3 phrases maximum."""

config = types.GenerateContentConfig(system_instruction=perso)


def nouveau_chat():
    return client.chats.create(model="gemini-flash-latest", config=config)


chat = nouveau_chat()
print("Atlas : Salam ! ('/reset' pour effacer ma mémoire, 'bye' pour quitter)")

while True:
    message = input("Toi : ")
    if message == "bye":
        print("Atlas : Bslama !")
        break
    if message == "/reset":
        chat = nouveau_chat()          # nouvelle conversation = mémoire vide
        print("Atlas : Mémoire effacée, on repart de zéro !")
        continue                       # on repasse directement à la question suivante
    reponse = chat.send_message(message)
    print("Atlas :", reponse.text)
