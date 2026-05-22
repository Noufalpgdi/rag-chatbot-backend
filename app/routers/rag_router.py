from fastapi import APIRouter,UploadFile,File
from app.services.pdf_service import extract_pdf_text
from app.services.chunk_service import split_text_into_chunks
from app.services.embedding_service import create_embedding
from app.services.vector_store_service import store_chunks
from app.services.retrieval_service import search_chunks
from app.schemas.rag_schema import QuestionRequest
from app.services.ai_service import generate_answer


router = APIRouter(
    prefix="/rag",
    tags=["RAG"]
)


@router.get("/")
def home():

    return {
        "message": "RAG chatbot backend running"
    }




@router.post("/upload")
async def upload_pdf(
    file: UploadFile = File(...)
):

    text = extract_pdf_text(file)

    chunks = split_text_into_chunks(text)

    embeddings = []

    for chunk in chunks:

        embedding = create_embedding(chunk)

        embeddings.append(embedding)

    store_chunks(
        chunks,
        embeddings
    )

    return {

        "message": "PDF processed successfully",

        "total_chunks": len(chunks)
    }




@router.post("/ask")
async def ask_question(
    request: QuestionRequest
):

    query_embedding = create_embedding(
        request.question
    )

    relevant_chunks = search_chunks(
        query_embedding
    )

    answer = generate_answer(
        request.question,
        relevant_chunks
    )

    return {

        "question": request.question,

        "relevant_chunks": relevant_chunks,

        "answer": answer
    }