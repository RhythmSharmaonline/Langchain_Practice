from langchain_core.messages import AIMessage, SystemMessage , HumanMessage
from langchain_core.prompts import ChatPromptTemplate
from langchain_google_genai import ChatGoogleGenerativeAI

chat_template = ChatPromptTemplate.from_messages([
    ('system','Hello I am your {domain} expert'),
    ('human', 'Explain this {topic}')
])

prompt = chat_template.invoke({'domain':'AI','topic':'Tech'})

print(prompt)

