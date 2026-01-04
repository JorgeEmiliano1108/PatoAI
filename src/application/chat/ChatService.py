from src.domain.ports.IAIProvider import IAIProvider
#from src.domain.ports.IVectorRepository import IvectorRepository

class ChatService:
    def __init__(self, ai_provider: IAIProvider):
        self.ai_provider = ai_provider
        #self.vector_repo = vector_repo

    def consultar(self, pregunta: str) -> str:
        #Busca contexto en la base de datos vectorial
        #contexto = self.vector_repo.buscar_similares(pregunta)
        contexto_simulado = ["El tomate requiere mucho sol y riego regular."]

        #Llama al modelo
        respuesta = self.ai_provider.generar_respuesta(pregunta, contexto_simulado)

        return respuesta

