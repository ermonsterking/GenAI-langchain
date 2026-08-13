from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import PyPDFLoader

loader = PyPDFLoader("python.pdf")

docs = loader.load()

splitter = CharacterTextSplitter(
    chunk_size=200,
    chunk_overlap=0,
    separator=""
)

result = splitter.split_documents(docs)

print("Number of chunks:", len(result))

for i, chunk in enumerate(result):
    print(f"\n--- Chunk {i} ---")
    print(chunk.page_content)