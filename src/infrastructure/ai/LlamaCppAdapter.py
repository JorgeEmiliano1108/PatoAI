import os
from typing import List 
from llama_cpp import Llama
from src.domain.ports.IAIProvider import IAIProvider

class LlamaCppAdapter(IAIProvider):
    def __init__(self, model_path: str):
        if not os.path.exists(model_path):
            raise FileNotFoundError(f"No se encontró el modelo en: {model_path}")
        
        # Inicialización del modelo 
        # n_ctx=2048/4096 es el tamaño de la memoria de contexto
        # n_gpu_layers=-1 intenta usar toda la GPU disponible.
        print(f"--> Cargando LLM desde: {model_path}...")
        self.llm = Llama(
            model_path=model_path,
            n_ctx=2048, 
            n_gpu_layers=-1,
            verbose=False
        )
    
    def generar_respuesta(self, prompt: str, contexto: List[str]) -> str:
        contexto_str = "\n".join(contexto)
        
        # Formato de Prompt 
        full_prompt = f"""<|system|>
        Eres un asistente agrícola experto. Usa el siguiente contexto para responder. Si no sabes, dilo.
        Contexto: {contexto_str}
        </s>
        <|user|>
        {prompt}
        </s>
        <|assistant|>
        """

        #
        output = self.llm(
            full_prompt,
            max_tokens=512,
            stop=["</s>", "<|user|>", "User:"], # Tokens de parada para que deje de hablar
            echo=False
        )

        return output["choices"][0]["text"].strip()
    
    def obtener_embeddings(self, texto: str) -> List[float]:
        return self.llm.create_embedding(texto)["data"][0]["embedding"]