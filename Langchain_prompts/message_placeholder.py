from langchain_core.prompts import ChatPromptTemplate, load_prompt, MessagesPlaceholder
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
#chat template = PromptTemplate(

chat_template = ChatPromptTemplate([
    ('system', "You are a helpful customer service representative."),
    MessagesPlaceholder(variable_name='chat_history'),
    ('human', '{query}'),
])

chat_history = []

# load chathistory from a file or database

with open('chat_history.txt', 'r') as f:
    chat_history.extend(f.readlines())


print(chat_history)

  # create prompt

prompt = chat_template.invoke({
    'chat_history': chat_history,
    'query': 'What is the status of my order?'
  })

print(prompt) 
