import sys
import os

#Configuarción de rutas
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.infrastructure.ai.LlamaCppAdapter import LlamaCppAdapter

def main():
   print("Iniciando prueba")

   #Define donde está el modelo  
   model_path="data/models/tinyllama-1.1b-chat-v1.0.Q4_K_M.gguf"

   #Verificación de seguridad
   if not os.path.exists(model_path):
      print(f"Error: No se encontró el archivo en: {model_path}")
      return
   
   try:
       #Carga el cerebro
       print(f"Cargando modelo")
       bot = LlamaCppAdapter(model_path=model_path)

      #Define la prueba
      #TinyLlama inglés nativo
       pregunta = "List 3 essential nutrients for plants."
       contexto = ["Nitrogen, Phosphorus, and Potassium are the primary macronutrients."]
       
       print(f"\n Pregunta: {pregunta}")
       print("Generando respuesta...\n")
      
      #Ejecuta inferencia
       respuesta = bot.generar_respuesta(prompt=pregunta, contexto=contexto)
      
       print("=" * 60)
       print(f"Respuesta:\n{respuesta}")
       print("=" * 60)
       print("\n Inferencia exitosa.")
   
   except Exception as e:
       print(f"\n Ocurrió un error: {e}")
       import traceback
       traceback.print_exc()

if __name__ == "__main__":
    main()

