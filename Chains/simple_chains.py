from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b',temperature=0.7,api_key=os.getenv('GROQ_API_KEY'))

template = PromptTemplate(template='Give 5 facts on this {topic}',input_variables=['topic'])

parser =  StrOutputParser()
chain = template | model | parser
response = chain.invoke({'topic':'Black Hole'})
print(response)

chain.get_graph().print_ascii() # For Creating a Graph of Flow


