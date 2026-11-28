import os 
from langchain_google_genai import ChatGoogleGenerativeAI
from dotenv import load_dotenv
import streamlit as st 
from langchain_core.prompts import PromptTemplate

load_dotenv()

st.set_page_config('Gemini Chat', page_icon='')
st.header('Gemini Chat Model UI')
user_input= st.text_input('Enter Your Prompt')

# model_select = st.selectbox('Model Selection',['Gemini-4-hydrogen','Gemma-4-31b-it']) # Just for usecase

role_select = st.selectbox('Role',['ML Engineer','AI Engineer','Data Scientist','Gen AI Developer'])
max_output_length= st.slider('Select the Output Tokens',min_value=0,max_value=300,value=100,step=2)
inp_style= st.selectbox('Input Style',['Beginner_Friendly','Math Related','Code-Heavy'])

#Template of Prompt
template = PromptTemplate(
        input_variables=['role','input_style','max_output_token','query'],
        validate_template=True,
        template="""
                User Input:
                {query}
                You are a {role}.
    
                Output Length:
                {max_output_token}
    
                Input Style:
                {input_style}
    
                Instructions:
                - Think step by step.
                - Give concise explanations.
                - Use bullet points where appropriate.
                - If information is insufficient, say so instead of guessing.
                """
)


if st.button('Get Answer'):
    if user_input.strip()=="":
        st.warning("Enter a Prompt")

    else:
        model = ChatGoogleGenerativeAI(model='gemini-4-hydrogen',temperature=0.7)

        # Setting Variable to Values
        prompt = template.invoke({
                        'role':role_select,
                        'max_output_token': max_output_length,
                        'input_style':inp_style,
                        'query':user_input
                    })
        
    response = model.invoke(prompt)
    st.write(response.text)

