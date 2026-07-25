"""
============================================================
ARCHIVO: config.py
PARA QUÉ SIRVE:
  Centraliza la configuración del proyecto (API keys, URLs, etc.).
  Lee variables del archivo .env y las expone como constantes Python.

QUÉ CÓDIGO SE ESCRIBE AQUÍ:
  - load_dotenv() para cargar el archivo .env
  - os.getenv("NOMBRE_VARIABLE") para leer cada secreto/config
  - Constantes como GEMINI_API_KEY, MODEL_NAME, etc.

POR QUÉ EXISTE:
  Evita hardcodear secretos en el código fuente.
  Si mañana cambias de API key, solo editas .env, no el resto del código.

IMPORTANTE:
  Nunca subas el archivo .env a Git (contiene secretos).
============================================================
"""

import os
from dotenv import load_dotenv

# Carga las variables definidas en el archivo .env al entorno del proceso
load_dotenv()

# Lee la API key de Gemini desde el entorno (definida en .env)
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")
