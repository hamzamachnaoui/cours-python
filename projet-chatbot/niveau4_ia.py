from google import genai

client = genai.Client(api_key="TA_CLE_ICI")
chat = client.chats.create(model="gemini-flash-latest")

print("Atlas : Salut ! ('bye' pour quitter)")

while True:
    message = input("Toi : ")
    if message == "bye":
        print("Atlas : À bientôt !")
        break
    reponse = chat.send_message(message)
    print("Atlas :", reponse.text)
