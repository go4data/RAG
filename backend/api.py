from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from backend.rag_engine import process_query

app = FastAPI()

class SearchRequest(BaseModel):
    query: str

@app.post("/search")
def search(request: SearchRequest):

    return process_query(request.query)


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # For development
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)