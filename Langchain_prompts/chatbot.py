from langchain_groq import ChatGroq
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from dotenv import load_dotenv


load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",   # or another Groq-supported model
    temperature=0,
)

chat_history = [
    SystemMessage(content="You are a helpful assistant that provides concise and accurate information."),
]

while True:
    user_input = input("You: ")
    chat_history.append(HumanMessage(content=user_input))
    
    if user_input.lower() == 'exit':
        break
    
    chat_history.append({
        "role": "user",
        "content": user_input
        })
    result = model.invoke(chat_history)
    chat_history.append(AIMessage(content=result.content))

    chat_history.append({
        "role": "assistant",
        "content": result.content
        })
    

    print("AI:", result.content)

