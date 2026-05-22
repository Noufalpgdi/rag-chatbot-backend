from app.services.vector_store_service import collection


def search_chunks(
    query_embedding,
    top_k=3
):

    results = collection.query(

        query_embeddings=[query_embedding],

        n_results=top_k
    )

    return results["documents"][0]