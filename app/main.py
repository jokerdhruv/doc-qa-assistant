from fastapi import FastAPI
app = FastAPI()



@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/documents/{doc_id}")
def get_doc(doc_id : int):
    return {"doc_id" : doc_id , "filename" : "report.pdf"}