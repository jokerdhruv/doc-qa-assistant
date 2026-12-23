from fastapi import FastAPI
from pydantic import BaseModel
from app.llm import summarize_text
from app.llm import fetch_Rating



app = FastAPI()





@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/documents/{doc_id}")
def get_doc(doc_id : int):
    return {"doc_id" : doc_id , "filename" : "report.pdf"}


class DocumentIn(BaseModel):
    title: str
    content: str

@app.post("/documents")
def create_doc(doc : DocumentIn):
    return {"title" : doc.title , "characters" : len(doc.content)}



@app.post("/ratings")
def fetch_rating(doc:DocumentIn):
    return fetch_Rating(doc.content)

@app.post("/summarize")
def summarize(doc: DocumentIn):
    return summarize_text(doc.content)