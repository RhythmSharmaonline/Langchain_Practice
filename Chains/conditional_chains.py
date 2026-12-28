import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser,PydanticOutputParser
from langchain_core.runnables import RunnableParallel, RunnableBranch ,RunnableLambda
from pydantic import BaseModel, Field
from typing import Literal

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b',temperature=0.7,api_key=os.getenv('GROQ_API_KEY'))

# Str Parser 
parser1 = StrOutputParser()

class Feedback(BaseModel):
    sentiment: Literal['Positive','Negative'] = Field(description='Analyse the feedback to give the sentiment of it')

# Pydantic Parser
parser2 = PydanticOutputParser(pydantic_object=Feedback)

prompt1 = PromptTemplate(template= 'Analyse the feedback and tell me the sentiment of it for positive and negative\n{feedback}\n {format_instruction}',
                          input_variables=['feedback'],
                          partial_variables={'format_instruction': parser2.get_format_instructions()})

prompt2 = PromptTemplate(template='generate a feedback on basis of positive sentiment\n{feedback}',input_variables=['feedback'])
prompt3 = PromptTemplate(template='generate a feedback on basis of negative sentiment\n{feedback}',input_variables=['feedback'])

# Chains
sentiment_chain = prompt1 | model | parser2

branch_chain = RunnableBranch(
    (lambda x:x.sentiment=='Positive',prompt2 | model | parser1),
    (lambda x:x.sentiment=='Negative',prompt3 | model | parser1),
    RunnableLambda(lambda x: 'No sentiment generated')
)

merge_chain = sentiment_chain | branch_chain    # Must put Chains in Sequence
# Feedback
feedback= '''Loved the packaging best for gifting purpose the packaging look so Royal it smells good feels like a middle east perfume'''

response = merge_chain.invoke({'feedback':feedback})
print(response)
merge_chain.get_graph().print_ascii()


