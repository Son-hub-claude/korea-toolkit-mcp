# packages: langchain langchain-core langchain-text-splitters
# task: split documents and search a vector store
from langchain_core.documents import Document
from langchain_core.embeddings import DeterministicFakeEmbedding
from langchain_core.runnables import RunnableLambda, RunnablePassthrough
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_text_splitters import RecursiveCharacterTextSplitter

docs = [
    Document(page_content="Python is a programming language. " * 10, metadata={"source": "py"}),
    Document(page_content="The Eiffel Tower is in Paris. " * 10, metadata={"source": "paris"}),
    Document(page_content="Cats sleep most of the day. " * 10, metadata={"source": "cats"}),
]

splitter = RecursiveCharacterTextSplitter(chunk_size=120, chunk_overlap=20, add_start_index=True)
chunks = splitter.split_documents(docs)
print(len(chunks), "chunks")

store = InMemoryVectorStore(DeterministicFakeEmbedding(size=64))
ids = store.add_documents(chunks)

query = "Where is the Eiffel Tower?"
for doc, score in store.similarity_search_with_score(query, k=3):
    print(round(score, 3), doc.metadata["source"], doc.page_content[:40])

retriever = store.as_retriever(search_type="mmr", search_kwargs={"k": 2, "fetch_k": 6})


def format_docs(found):
    return "\n".join(d.page_content for d in found)


chain = {"context": retriever | RunnableLambda(format_docs), "question": RunnablePassthrough()}
result = RunnablePassthrough().invoke(chain) if False else retriever.invoke(query)
print(format_docs(result))
store.delete(ids[:2])
print("remaining:", len(store.store))
