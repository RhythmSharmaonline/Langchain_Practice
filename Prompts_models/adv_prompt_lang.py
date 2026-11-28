import os 
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st 
from langchain_core.prompts import PromptTemplate, load_prompt

load_dotenv()

# if not os.getenv("GEMINI_API_KEY"):
#     st.warning("GEMINI_API_KEY Not Found")
#     st.stop()

st.set_page_config('Gemini Chat', page_icon="\U0001f600")
st.header('Gemini Chat Model UI')
user_input= st.text_input('Enter Your Prompt')
research_paper_select = st.selectbox('Select Research Paper',['Attention is all you need','Deep Residual Learning for Image Recognition','Grad Coach and Paperpile'])

# model_select = st.selectbox('Model Selection',['Gemini-4-hydrogen','Gemma-4-31b-it']) # Just for Practice Purposes

role_select = st.selectbox('Role',['ML Engineer','AI Engineer','Data Scientist','Gen AI Developer'])
max_output_length= st.slider('Select the Output Tokens',min_value=0,max_value=300,value=100,step=2)
inp_style= st.selectbox('Input Style',['Beginner_Friendly','Math Related','Code-Heavy'])

#Template of Prompt
template = load_prompt("Prompts_models/template.json")


if st.button('Get Answer'):
    if user_input.strip()=="":
        st.warning("Enter a Prompt")

    else:
        model = ChatGoogleGenerativeAI(model='gemini-4-hydrogen',temperature=0.7)
        # Using Chains instead of Prompt or User Invoke
        chain = template | model
        response = chain.invoke({
                        'role':role_select,
                        'max_output_token': max_output_length,
                        'research_paper': research_paper_select,
                        'input_style':inp_style,
                        'query':user_input
                    })
        st.write(response.text)


