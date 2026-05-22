import chromadb

client = chromadb.PersistentClient(
    path="app/chroma_db"
)

collection = client.get_or_create_collection(
    name="rag_collection"
)


def store_chunks(
    chunks,
    embeddings
):

    for i in range(len(chunks)):

        collection.add(

            documents=[chunks[i]],

            embeddings=[embeddings[i]],

            ids=[str(i)]
        )