from langchain_core.prompts import ChatPromptTemplate
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage

chat_template =ChatPromptTemplate([
    ('system', "You are a helpful {domain} assistant."),
    ('human', "Explain the topic of {topic} in a clear and concise manner."),
    # SystemMessage(content="You are a helpful {domain} assistant."),
    # HumanMessage(content="Explain the topic of {topic} in a clear and concise manner."),

])

prompt = chat_template.invoke({
    'domain': 'geography','topic': 'capital cities'
})

print(prompt)