# packages: chromadb
# task: store and query documents in a vector database
import hashlib

import chromadb
from chromadb import Documents, EmbeddingFunction, Embeddings


class HashEmbedding(EmbeddingFunction):
    def __init__(self):
        pass

    def __call__(self, input: Documents) -> Embeddings:
        vectors = []
        for text in input:
            vec = [0.0] * 64
            for word in text.lower().split():
                vec[int(hashlib.md5(word.encode()).hexdigest(), 16) % 64] += 1.0
            vectors.append(vec)
        return vectors


client = chromadb.PersistentClient(path="chroma_db")
collection = client.get_or_create_collection(
    name="notes", embedding_function=HashEmbedding(), metadata={"hnsw:space": "cosine"}
)
collection.upsert(
    ids=["1", "2", "3"],
    documents=["python is great for scripting", "the weather is sunny today", "python packaging with pip"],
    metadatas=[{"topic": "code"}, {"topic": "weather"}, {"topic": "code"}],
)

result = collection.query(query_texts=["python scripting"], n_results=2, where={"topic": "code"})
for doc, dist in zip(result["documents"][0], result["distances"][0]):
    print(round(dist, 3), doc)

collection.update(ids=["2"], documents=["rain expected tomorrow"])
print(collection.get(ids=["2"])["documents"])
collection.delete(where={"topic": "weather"})
print("count:", collection.count())
print([c.name for c in client.list_collections()])
