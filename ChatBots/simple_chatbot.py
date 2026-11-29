import langchain_core
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model='gemini-4-hydrogen',temperature = 0.7)
chat_history = []
while True:
    user_query = input("User:")
    chat_history.append(user_query)
    if user_query=="exit":
        break

    response = model.invoke(chat_history)
    chat_history.append(response.text)
    print("AI: ",response.text)
