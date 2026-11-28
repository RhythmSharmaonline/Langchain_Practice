import os 
from dotenv import load_dotenv
from google import genai

from langchain_google_genai import ChatGoogleGenerativeAI

load_dotenv()

model= ChatGoogleGenerativeAI(
    model= 'gemini-4-hydrogen',
    temperature = 0.7,
    api_key = os.getenv("GOOGLE_API_KEY")
)

response = model.invoke("10 Unique names?")
print(response.text)
