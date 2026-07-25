"""
============================================================
ARCHIVO: clients/base.py
PARA QUÉ SIRVE:
  Define la INTERFAZ abstracta (contrato) que TODO cliente LLM
  debe cumplir. No habla con ninguna API real: solo declara
  "qué métodos deben existir".

QUÉ CÓDIGO SE ESCRIBE AQUÍ:
  - Clase abstracta (ABC) BaseLLMClient
  - Métodos @abstractmethod: generate() y stream()
  - Firmas tipadas con schemas (ChatMessage, ModelResponse)

CONCEPTO CLAVE — Polimorfismo:
  GeminiClient, OpenAIClient, etc. heredan de BaseLLMClient.
  El resto del código (main.py) puede usar "cualquier cliente"
  sin saber cuál es el proveedor concreto.

  Ejemplo futuro:
    client: BaseLLMClient = GeminiClient()  # o OpenAIClient()
    await client.generate(messages)         # misma llamada
============================================================
"""

from abc import ABC, abstractmethod
from schemas import ChatMessage, ModelResponse


class BaseLLMClient(ABC):
    """
    Contrato base para clientes de modelos de lenguaje.

    ABC = Abstract Base Class: no se instancia directamente.
    Obliga a las subclases a implementar generate y stream.
    """

    @abstractmethod
    async def generate(self, messages: list[ChatMessage]) -> ModelResponse:
        """
        Genera una respuesta completa de una sola vez.
        Espera a que el modelo termine y devuelve todo el texto.
        """
        pass

    @abstractmethod
    async def stream(self, message: list[ChatMessage]):
        """
        Devuelve la respuesta en streaming (token a token / trozo a trozo).
        Útil para UX tipo ChatGPT: el texto aparece progresivamente.
        """
        pass
