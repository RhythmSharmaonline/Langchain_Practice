from langchain.messages import SystemMessage, AIMessage, HumanMessage
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv

load_dotenv()

model = ChatGoogleGenerativeAI(model ='gemini-4-hydrogen',temperature = 0.7)

message = [
    SystemMessage(content='Hello System Message'),
    HumanMessage(content='Capital of India')
]

result = model.invoke(message)
message.append(AIMessage(content=result.content))

print(message)