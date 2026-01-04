from abc import ABC, abstractmethod
from typing import List

class IAIProvider(ABC):
    @abstractmethod
    def generar_respuesta(self, prompt: str, contexto: List[str]) -> str:
        """Genera una respuesta basada en un prompt y u contexto recuperado (RAG)."""
        pass
    @abstractmethod
    def obtener_embeddings(self, texto: str) -> List[float]:
        """
        Convierte texto a vectores para la búsqueda semántica.
        """
        pass