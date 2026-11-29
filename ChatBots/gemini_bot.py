import os 
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage, SystemMessage, AIMessage
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model = 'gemini-4-hydrogen',temperature = 0.7)

chat_history = [
    SystemMessage(content='Hello I am your assitant here')
]
while True:
    user_input = input('Prompt:')
    chat_history.append(HumanMessage(content =user_input))
    if user_input=='exit':
        break
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content = result.content))
    print("AI: ",result.text)

print(chat_history)



