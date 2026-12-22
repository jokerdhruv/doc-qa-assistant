from fastapi import FastAPI
from pydantic import BaseModel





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