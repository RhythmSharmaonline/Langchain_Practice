from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
import os
from langchain_core.output_parsers import StrOutputParser

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b',temperature=0.7,api_key=os.getenv('GROQ_API_KEY'))

template1 = PromptTemplate(template='Give details on this {topic}',input_variables=['topic'])
template2 = PromptTemplate(template='Give 5 pointer Summary on that in {text}', input_variables=['text'])


parser =  StrOutputParser()
chain = template1 | model | parser | template2 | model | parser
response = chain.invoke({'topic':'Employment In india'})
print(response)

chain.get_graph().print_ascii() # For Creating a Graph of Flow 

