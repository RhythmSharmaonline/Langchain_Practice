import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnableParallel

load_dotenv()

model = ChatGroq(model='openai/gpt-oss-20b',temperature=0.7,api_key=os.getenv('GROQ_API_KEY'))
# Prompts
prompt1 = PromptTemplate(template='Generate short Notes from this {text}',input_variables=['text'])
prompt2 = PromptTemplate(template='Generate only Quiz questions from this {doc}',input_variables=['doc'])
prompt3 = PromptTemplate(template='Merge these 2 prompt data Notes->{notes} and Quiz Questions->{quiz}',input_variables=['notes','quiz'])

# Parser
parser = StrOutputParser()
# Parallel Chains
runnable_chains = RunnableParallel({
    'notes': prompt1 | model | parser,
    'quiz': prompt2 | model | parser
})
# Merging Chains
merge_chain = prompt3 | model | parser 

final_merge = runnable_chains | merge_chain

doc = '''TON 618 (abbreviation of Tonantzintla 618) is a hyperluminous, broad-emission-line, radio-loud quasar, and Lyman-alpha blob[2] located near the border of the constellations Canes Venatici and Coma Berenices, with the projected comoving distance of approximately 5.59 gigaparsecs (18.2 billion light-years) from Earth.[a] It contains one of the most massive black holes ever found, with its mass variously reported as 40.7 billion times the Sun's mass (M☉)[3]: 5 [4] or 66 billion M.'''
response = final_merge.invoke({'text':doc,
                               'doc':doc})

print(response)

final_merge.get_graph().print_ascii()