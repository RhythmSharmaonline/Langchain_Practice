from langchain_core.prompts import PromptTemplate

template = PromptTemplate(
        input_variables=['role','input_style','max_output_token','query','research_paper'],
        validate_template=True,
        template="""
                User Input:
                {query}
                You are a {role}.
    
                Output Length:
                {max_output_token}

                Research Paper: 
                {research_paper}
    
                Input Style:
                {input_style}
    
                Instructions:
                - Think step by step.
                - Give concise explanations.
                - Use bullet points where appropriate.
                - If information is insufficient, say so instead of guessing.
                """
)

template.save('template.json')



