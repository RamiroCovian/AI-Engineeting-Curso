"""
============================================================
ARCHIVO: clients/gemini_client.py
PARA QUÉ SIRVE:
  Implementación CONCRETA del cliente para Google Gemini.
  Aquí sí va el código que habla con la API real de Gemini.

QUÉ CÓDIGO SE ESCRIBE AQUÍ:
  - Clase GeminiClient que hereda de BaseLLMClient
  - __init__: crea el cliente oficial de google-genai con la API key
  - generate(): llama a la API y espera la respuesta completa
  - stream(): llama a la API en modo stream y hace yield de trozos

FLUJO TÍPICO:
  1. Recibe list[ChatMessage] (formato interno del proyecto)
  2. Los convierte al formato que espera Gemini (prompt string)
  3. Llama a la SDK de Google (aio = async)
  4. Devuelve ModelResponse o yield de strings (formato interno)

SI QUIERES AGREGAR OTRO PROVEEDOR:
  Crea openai_client.py / anthropic_client.py siguiendo el mismo patrón:
  heredar BaseLLMClient e implementar generate + stream.
============================================================
"""

from google import genai
from schemas import ChatMessage, ModelResponse
from config import GEMINI_API_KEY
from clients.base import BaseLLMClient


class GeminiClient(BaseLLMClient):
    def __init__(self, model: str = "gemini-3.1-flash-lite"):
        # Nombre del modelo a usar (puedes cambiarlo al instanciar)
        self.model = model
        # Cliente oficial de Google GenAI, autenticado con la API key
        self.client = genai.Client(api_key=GEMINI_API_KEY)

    async def generate(self, messages: list[ChatMessage]) -> ModelResponse:
        """Respuesta completa (no streaming)."""
        try:
            # Convierte nuestros ChatMessage al texto que Gemini espera
            prompt = "\n".join(
                f"{message.role}: {message.content}" for message in messages
            )
            # aio = API asíncrona (no bloquea el event loop)
            response = await self.client.aio.models.generate_content(
                model=self.model,
                contents=prompt,
            )
            # Envuelve el texto en nuestro schema común
            return ModelResponse(text=response.text)
        except Exception as e:
            return ModelResponse(text=f"Error: {e}")

    async def stream(self, messages: list[ChatMessage]):
        """Respuesta progresiva: yield de cada trozo de texto."""
        try:
            prompt = "\n".join(
                f"{message.role}: {message.content}" for message in messages
            )
            stream = await self.client.aio.models.generate_content_stream(
                model=self.model, contents=prompt
            )
            # Cada chunk puede traer un pedazo de texto; lo vamos entregando
            async for chunk in stream:
                if chunk.text:
                    yield chunk.text
        except Exception as e:
            yield f"Error: {e}"
