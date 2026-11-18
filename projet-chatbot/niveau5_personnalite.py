from google import genai
from google.genai import types

client = genai.Client(api_key="TA_CLE_ICI")

perso = """Tu es Atlas, un assistant marocain sympa et drôle.
Tu aides les débutants en programmation.
Réponds en français simple, en 3 phrases maximum."""

chat = client.chats.create(
    model="gemini-flash-latest",
    config=types.GenerateContentConfig(system_instruction=perso),
)

print("Atlas : Salam ! Je suis Atlas. ('bye' pour quitter)")

while True:
    message = input("Toi : ")
    if message == "bye":
        print("Atlas : Bslama !")
        break
    reponse = chat.send_message(message)
    print("Atlas :", reponse.text)
