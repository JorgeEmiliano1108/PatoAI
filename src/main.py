import sys
import os
from contextlib import asynccontextmanager
from fastapi import FastAPI, HTTPException

# Asegurar rutas
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.infrastructure.ai.LlamaCppAdapter import LlamaCppAdapter
from src.application.dtos.chat_dtos import ChatRequest, ChatResponse

# VARIABLES GLOBALES
model_path = "data/models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"
ai_adapter = None

# Ciclo de vida: Carga modelo al arrancar la app, no en cada petición
@asynccontextmanager
async def lifespan(app: FastAPI):
    global ai_adapter
    print("Arrancando tractor...")
    
    if os.path.exists(model_path):
        print(f"Cargando modelo desde: {model_path}")
        # Instanciamos el adaptador una sola vez
        ai_adapter = LlamaCppAdapter(model_path)
        print("Modelo listo")
    else:
        print(f"ERROR: No se encontró el modelo en {model_path}")
    
    yield
    
    print("Apagando tractor...")
    #Aquí libera memoria si es necesario

#Inicializa FastAPI
app = FastAPI(title="AgriAI Desktop Backend", lifespan=lifespan)

@app.get("/")
def health_check():
    return {"status": "online", "system": "AgriAI v1.0"}

@app.post("/api/chat", response_model=ChatResponse)
def chat_endpoint(request: ChatRequest):
    if not ai_adapter:
        raise HTTPException(status_code=503, detail="El modelo de IA no está listo.")
    
    try:
        #Recibe pregunta
        user_msg = request.message
        
        #Busca en la DB vectorial los libros relevantes
        contexto_dummy = ["El pH ideal para el maíz es entre 5.8 y 7.0."]
        
        #Genera respuesta
        print(f"Procesando: {user_msg}")
        respuesta_ia = ai_adapter.generar_respuesta(prompt=user_msg, contexto=contexto_dummy)
        
        return ChatResponse(response=respuesta_ia)
        
    except Exception as e:
        print(f"Error en chat: {e}")
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    # Correr el servidor en el puerto 8000
    uvicorn.run(app, host="127.0.0.1", port=8000)