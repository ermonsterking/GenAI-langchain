from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.prompts import PromptTemplate, load_prompt
from langchain_core.output_parsers import StrOutputParser


load_dotenv()

prompt1 = PromptTemplate(
    template = 'Genearte a deteailed report on {topic}',
    input_variables = ['topic']
)

prompt2 = PromptTemplate(
    template='Generate a 5 pointer summary from the following text \n {text}',
    input_variables = ['text']

)


model = ChatGroq(
    model="openai/gpt-oss-120b",   # or another Groq-supported model
    temperature=0,
)
parser = StrOutputParser()

chain = prompt1 | model | parser | prompt2 |model| parser

result  = chain.invoke({'topic':'Unemployment in India'})

print(result)

chain.get_graph().print_ascii()