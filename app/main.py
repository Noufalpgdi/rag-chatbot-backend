from fastapi import FastAPI
from app.routers import rag_router

app=FastAPI()
app.include_router(rag_router.router)