from langchain_antropic import chatAnthropic
from dotenv import load_dotenv

load_dotenv()  # Load environment variables from .env file

model = chatAnthropic(model_name="claude-2", temperature=0.7, max_completion_tokens=1000)  # Initialize the chat model with specified parameters_

result = model.invoke("Where is the nearest coffee shop?")  # Invoke the model with a prompt

print(result.content)  # Print the result from the model