"""
============================================================
ARCHIVO: main.py
PARA QUÉ SIRVE:
  Punto de entrada del programa (lo que ejecutas con: python main.py).
  Orquesta el flujo: crea el cliente, arma mensajes, imprime resultados.

QUÉ CÓDIGO SE ESCRIBE AQUÍ:
  - Función async main() con el "demo" o flujo principal
  - Instanciación del cliente (GeminiClient, u otro)
  - Creación de list[ChatMessage] con el prompt del usuario
  - Llamadas a generate() y/o stream()
  - asyncio.run(main()) para arrancar el event loop

QUÉ NO VA AQUÍ:
  - Lógica de la API de Gemini (eso va en clients/)
  - Definición de schemas (eso va en schemas.py)
  - Lectura de API keys (eso va en config.py)

CÓMO EJECUTAR:
  python main.py
============================================================
"""

import asyncio
from clients.gemini_client import GeminiClient
from schemas import ChatMessage


async def main():
    # 1) Creamos el cliente concreto (cumple el contrato BaseLLMClient)
    client = GeminiClient()

    # 2) Armamos la conversación como lista de mensajes tipados
    messages = [
        ChatMessage(
            role="user",
            content="Cual es la capital de Argentina?. Decimelo en una oracion.",
        )
    ]

    # 3) Respuesta normal: espera el texto completo
    print("=== Respuesta normal ===")
    response = await client.generate(messages)
    print(response.text)

    # 4) Streaming: imprime token a token a medida que llegan
    print("\n=== Steaming ===")
    async for token in client.stream(messages):
        print(token, end="", flush=True)
    print("")


# Solo corre main() si este archivo se ejecuta directamente
# (no si se importa desde otro módulo)
if __name__ == "__main__":
    asyncio.run(main())
