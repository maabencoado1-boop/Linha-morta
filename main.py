from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel

app = FastAPI(title="Linha Morta API", version="0.1.0")
app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:5173"], allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

class ChatRequest(BaseModel):
    character_id: str
    message: str

@app.get("/health")
def health():
    return {"status": "ok", "project": "Linha Morta", "stage": "prototype"}

@app.get("/api/characters")
def characters():
    return [
        {"id":"noah","name":"Noah Almeida","role":"hacker"},
        {"id":"marina","name":"Marina Duarte","role":"amiga de Elisa"},
        {"id":"gabriel","name":"Gabriel Costa","role":"amigo de Elisa"},
    ]

@app.post("/api/chat")
def chat(body: ChatRequest):
    # Placeholder deliberado: o motor de IA só será conectado após definir
    # um provedor gratuito disponível e as regras de conhecimento narrativo.
    return {"status":"not_configured","message":"O motor de personagens ainda não foi conectado. Esta resposta não simula uma IA real.","character_id":body.character_id}
