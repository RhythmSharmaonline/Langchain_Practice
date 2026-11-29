from langchain_core.prompts import MessagesPlaceholder, ChatPromptTemplate

chat_temp = ChatPromptTemplate.from_messages([
    ('system','Hello I am Customer Support'),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human','{query}')
])

chat_history = []
with open('ChatBots/chat_hist.txt',encoding='utf-8') as f:
        chat_history.extend(f.readlines())

print(chat_history)


prompt = chat_temp.invoke({'chat_history':chat_history, 'query':'where is my topic'})

print(prompt)

