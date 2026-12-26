from fastapi import FastAPI, UploadFile
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama
from langchain.chains import RetrievalQA
import tempfile, os
app=FastAPI(title="RAG Chatbot")
emb=HuggingFaceEmbeddings(model_name="sentence-transformers/all-MiniLM-L6-v2")
db=None
@app.post("/upload")
async def upload(file:UploadFile):
    global db
    with tempfile.NamedTemporaryFile(delete=False,suffix=".pdf") as f:
        f.write(await file.read()); path=f.name
    docs=PyPDFLoader(path).load(); os.unlink(path)
    chunks=RecursiveCharacterTextSplitter(chunk_size=1000,chunk_overlap=200).split_documents(docs)
    db=Chroma.from_documents(chunks,emb)
    return {"chunks":len(chunks)}
@app.get("/ask")
def ask(q:str):
    if not db: return {"error":"upload PDF first"}
    qa=RetrievalQA.from_chain_type(llm=Ollama(model="llama3"),retriever=db.as_retriever(),return_source_documents=True)
    r=qa.invoke({"query":q})
    return {"answer":r["result"],"sources":[d.page_content[:300] for d in r["source_documents"]]}
