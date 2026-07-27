import os
from dotenv import load_dotenv

load_dotenv()

# 2. Opcional: Centralizar y exponer las variables de entorno
TAVILY_API_KEY = os.getenv("TAVILY_API_KEY")
GOOGLE_API_KEY = os.getenv("GOOGLE_API_KEY")
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

# Pequeña validación defensiva en desarrollo
if not TAVILY_API_KEY:
    raise ValueError("ERROR: Falta la variable TAVILY_API_KEY en el archivo .env")
