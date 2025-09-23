# main_teste.py - Backend super simples
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime

app = FastAPI()

import os

allowed_origins = os.getenv("ALLOWED_ORIGINS", "*")
if allowed_origins == "*":
    origins = ["*"]
else:
    origins = [origin.strip() for origin in allowed_origins.split(",") if origin.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origins,
    allow_methods=["*"],
    allow_headers=["*"],
)

class TestRequest(BaseModel):
    client_id: str
    client_name: str
    answers: dict

@app.get("/")
async def root():
    return {"message": "Backend teste funcionando!", "time": datetime.now().isoformat()}

@app.post("/api/v1/pipeline/start")
async def pipeline_test(request: TestRequest):
    return {
        "success": True,
        "message": f"Teste para {request.client_name}",
        "data": {
            "pense": "TESTE: Este é um PENSE de teste sem IA",
            "tvid": {"colors": ["#000", "#FFF"], "test": True},
            "chatbot": {"message": "Bot de teste"},
            "client": request.client_name
        }
    }

if __name__ == "__main__":
    import uvicorn
    print("🚀 Backend de TESTE rodando...")
    uvicorn.run(app, host="0.0.0.0", port=8080)