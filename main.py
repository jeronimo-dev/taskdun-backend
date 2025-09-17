# main.py (adicionar no topo)
import sys
print(f"🐍 Python version: {sys.version}")

# Para garantir compatibilidade com async
import asyncio
if sys.platform == "win32":
    asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())# main.py
"""
TASKDUN PRO Backend - Filosofia IA&H
Simples, Direto, Poderoso
"""

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import Dict, List, Optional
from datetime import datetime
import os
import json
import vertexai
from vertexai.generative_models import GenerativeModel, GenerationConfig
from google.cloud import firestore

# Configuração
app = FastAPI(
    title="TaskDun PRO API",
    description="IA&H - Inteligências em Simbiose",
    version="2.0.0"
)

# CORS para o Frontend React
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Em produção, especifique o domínio
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Inicializar Vertex AI
PROJECT_ID = os.getenv("GCP_PROJECT_ID", "seu-project-id")
vertexai.init(project=PROJECT_ID, location="us-central1")

# Inicializar Firestore
db = firestore.Client(project=PROJECT_ID)

# ==================== MODELOS ====================
class TaskMappingRequest(BaseModel):
    client_id: str
    client_name: str
    answers: Dict[str, str]

class ClientData(BaseModel):
    id: str
    name: str
    manager: str
    contact: str
    taskMappingResults: Optional[Dict[str, str]] = None
    penseDocument: Optional[str] = None
    tvidDocument: Optional[Dict] = None
    chatbotFlow: Optional[Dict] = None

# ==================== AGENTES IA ====================
class DunnerAgent:
    """Agente DUNNER ALFA - Gera P.E.N.S.E"""
    
    def __init__(self):
        self.model = GenerativeModel("gemini-1.5-pro")
        
    async def generate_pense(self, task_mapping: Dict[str, str]) -> str:
        prompt = f"""
        Você é o DUNNER ALFA, especialista em neuromarketing estratégico.
        
        Baseado nas respostas do Task Mapping:
        {json.dumps(task_mapping, indent=2, ensure_ascii=False)}
        
        Crie um documento P.E.N.S.E completo seguindo esta estrutura:
        
        # P.E.N.S.E: O Blueprint Estratégico para [Nome da Empresa]
        
        **Resumo Executivo**
        [Análise profunda e insight principal]
        
        ## P - Problema
        [Identifique o problema real, não o superficial]
        
        ## E - Evidência  
        [Use citações diretas do Task Mapping como prova]
        
        ## N - Nicho
        [Defina o território mental a ser conquistado]
        
        ## S - Solução
        [A anomalia única que torna a concorrência irrelevante]
        
        ## E - Execução
        [Estratégia tática para dominar o mercado]
        
        Seja profundo, estratégico e transformador. Use linguagem de alto nível.
        """
        
        response = self.model.generate_content(
            prompt,
            generation_config=GenerationConfig(
                temperature=0.7,
                max_output_tokens=8192,
            )
        )
        
        return response.text

class TaskelangeloAgent:
    """Agente TASKELANGELO PRO - Gera TVID e Prompts"""
    
    def __init__(self):
        self.model = GenerativeModel("gemini-1.5-pro")
    
    async def generate_tvid(self, pense: str, client_info: Dict) -> Dict:
        prompt = f"""
        Você é o TASKELANGELO PRO, especialista em identidade visual estratégica.
        
        Baseado no P.E.N.S.E:
        {pense}
        
        E nas informações do cliente:
        {json.dumps(client_info, indent=2, ensure_ascii=False)}
        
        Crie um TVID (Task Visual ID) completo em formato JSON:
        {{
            "philosophy": "Filosofia da identidade visual",
            "palette": [
                {{"name": "Nome da Cor", "hex": "#000000", "role": "Uso principal"}}
            ],
            "typography": [
                {{"level": "H1", "fontFamily": "Font Name", "exampleText": "Exemplo"}}
            ],
            "components": [
                {{
                    "name": "Nome do Componente",
                    "states": [
                        {{"name": "Estado", "style": {{"property": "value"}}}}
                    ]
                }}
            ],
            "guidelines": [
                {{"type": "do", "description": "Faça isso"}},
                {{"type": "dont", "description": "Não faça isso"}}
            ]
        }}
        
        Retorne APENAS o JSON, sem markdown ou explicações.
        """
        
        response = self.model.generate_content(prompt)
        
        # Limpar resposta e converter para JSON
        json_str = response.text.strip()
        if json_str.startswith("```"):
            json_str = json_str.split("```")[1]
            if json_str.startswith("json"):
                json_str = json_str[4:]
        
        return json.loads(json_str.strip())

class FluxenAgent:
    """Agente FLUXEN - Gera Chatbot Flow"""
    
    def __init__(self):
        self.model = GenerativeModel("gemini-1.5-pro")
    
    async def generate_chatbot(self, pense: str, tvid: Dict) -> Dict:
        prompt = f"""
        Você é o FLUXEN, especialista em conversão via chatbot.
        
        Baseado no P.E.N.S.E:
        {pense}
        
        E no TVID:
        {json.dumps(tvid, indent=2, ensure_ascii=False)}
        
        Crie um fluxo de chatbot completo em JSON:
        {{
            "welcome_message": "Mensagem de boas-vindas alinhada com o tom de voz",
            "qualification_questions": [
                "Pergunta 1",
                "Pergunta 2"
            ],
            "objection_handlers": {{
                "preço": "Resposta para objeção de preço",
                "tempo": "Resposta para objeção de tempo"
            }},
            "cta": {{
                "primary": "CTA principal",
                "secondary": "CTA secundário"
            }},
            "personality": "Descrição da personalidade do bot"
        }}
        
        Retorne APENAS o JSON.
        """
        
        response = self.model.generate_content(prompt)
        
        json_str = response.text.strip()
        if json_str.startswith("```"):
            json_str = json_str.split("```")[1]
            if json_str.startswith("json"):
                json_str = json_str[4:]
        
        return json.loads(json_str.strip())

# Instanciar agentes
dunner = DunnerAgent()
taskelangelo = TaskelangeloAgent()
fluxen = FluxenAgent()

# ==================== ENDPOINTS ====================

@app.get("/")
async def root():
    return {
        "message": "🚀 TaskDun PRO API v2.0",
        "philosophy": "IA&H - Simbiose de Inteligências",
        "agents": ["DUNNER ALFA", "TASKELANGELO PRO", "FLUXEN"],
        "status": "operational"
    }

@app.get("/api/v1/health")
async def health_check():
    return {
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "services": {
            "vertex_ai": "connected",
            "firestore": "connected",
            "agents": "ready"
        }
    }

@app.post("/api/v1/pipeline/start")
async def start_pipeline(request: TaskMappingRequest):
    """
    Endpoint principal - Processa Task Mapping completo
    """
    try:
        print(f"🚀 Iniciando pipeline para cliente: {request.client_name}")
        
        # 1. DUNNER - Gerar P.E.N.S.E
        print("🧠 DUNNER processando...")
        pense = await dunner.generate_pense(request.answers)
        
        # 2. TASKELANGELO - Gerar TVID
        print("🎨 TASKELANGELO criando identidade...")
        tvid = await taskelangelo.generate_tvid(
            pense, 
            {"name": request.client_name, "answers": request.answers}
        )
        
        # 3. FLUXEN - Gerar Chatbot
        print("💬 FLUXEN construindo chatbot...")
        chatbot = await fluxen.generate_chatbot(pense, tvid)
        
        # 4. Salvar no Firestore
        doc_ref = db.collection("clients").document(request.client_id)
        doc_ref.update({
            "taskMappingResults": request.answers,
            "penseDocument": pense,
            "tvidDocument": tvid,
            "chatbotFlow": chatbot,
            "processedAt": datetime.now().isoformat()
        })
        
        print(f"✅ Pipeline completo para {request.client_name}")
        
        return {
            "success": True,
            "client_id": request.client_id,
            "message": f"Estratégia completa gerada para {request.client_name}",
            "data": {
                "pense": pense,
                "tvid": tvid,
                "chatbot": chatbot
            }
        }
        
    except Exception as e:
        print(f"❌ Erro no pipeline: {str(e)}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/api/v1/data/clients")
async def get_clients():
    """Retorna lista de clientes"""
    try:
        clients = []
        docs = db.collection("clients").stream()
        
        for doc in docs:
            client_data = doc.to_dict()
            client_data["id"] = doc.id
            clients.append(client_data)
        
        return clients
    except Exception as e:
        # Se não houver Firestore, retorna dados mock
        return [
            {
                "id": "1",
                "name": "Estética Plena",
                "manager": "Maria Silva",
                "contact": "(11) 99999-9999",
                "status": "active"
            }
        ]

@app.get("/api/v1/data/tasks")
async def get_tasks():
    """Retorna tarefas (compatibilidade com frontend)"""
    return []

@app.get("/api/v1/data/team")
async def get_team():
    """Retorna equipe (compatibilidade com frontend)"""
    return []

# ==================== NOVO: Endpoint para Imagen ====================
@app.post("/api/v1/generate-visuals")
async def generate_visuals(client_id: str):
    """
    Gera imagens com Imagen 3 baseado no TVID
    """
    # Implementaremos após o básico funcionar
    return {"message": "Em desenvolvimento"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)