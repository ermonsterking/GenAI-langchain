from langchain_openai import chatOpenAI
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

model = chatOpenAI(model_name="gpt-4o", temperature=0.7, max_completion_tokens=1000)  # Initialize the chat model with specified parameters_

result = model.invoke("Where is the nearest coffee shop?")  # Invoke the model with a prompt

print(result.content)  # Print the result from the model