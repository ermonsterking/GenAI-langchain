from langchain_huggingface import ChatHuggingFace, HuggingFacePipeline
## for llm in local we uses the HuggingFacePipeline class to load the model from local path

# for assigning path to the model we can the following step

# import os

# os.environ["TRANSFORMERS_CACHE"] = 'D:/huggingface'_cache'
#   # Set the path to the local model directory


llm = HuggingFacePipeline.from_model_id(
    model_id="TinyLlama/TinyLlama-1.1B-Chat-v1.0",  # Specify the local model path
    task="text-generation",  # Specify the task type
    pipeline_kwargs=dict(
        temperature=0.7, 
        max_length=100
        )
  )

model = ChatHuggingFace(llm=llm)  # Initialize the chat model with specified parameters_

result = model.invoke("Explain Artificial Intelligence?")  # Invoke the model with a prompt
print(result.content)  # Print the result from the model
