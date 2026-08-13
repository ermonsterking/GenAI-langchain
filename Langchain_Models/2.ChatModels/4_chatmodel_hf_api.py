from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

model = ChatGroq(
    model="openai/gpt-oss-120b",   # or another Groq-supported model
    temperature=0,
)

response = model.invoke("What is machine learning?")
print(response.content)