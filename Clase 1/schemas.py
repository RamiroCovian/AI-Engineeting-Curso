"""
============================================================
ARCHIVO: schemas.py
PARA QUÉ SIRVE:
  Define los "contratos" de datos del proyecto (formas/estructuras).
  Aquí NO va lógica de negocio ni llamadas a APIs.
  Solo modelos que describen cómo se ven los mensajes y respuestas.

QUÉ CÓDIGO SE ESCRIBE AQUÍ:
  - Clases Pydantic (BaseModel) con campos tipados
  - Validación automática de datos de entrada/salida
  - Modelos reutilizables por clients, main, etc.

CONCEPTO CLAVE:
  Pydantic garantiza que los datos tengan el tipo correcto
  (ej: content debe ser str). Si no, lanza error temprano.
============================================================
"""

from pydantic import BaseModel


class ChatMessage(BaseModel):
    """
    Representa UN mensaje del chat (del usuario o del asistente).

    Campos típicos en conversaciones con LLMs:
      - role: quién habla ("user", "assistant", "system")
      - content: el texto del mensaje
    """

    role: str
    content: str


class ModelResponse(BaseModel):
    """
    Representa la respuesta FINAL del modelo.

    Se usa para devolver un formato uniforme, sin importar
    si el proveedor es Gemini, OpenAI u otro.
    """

    text: str
