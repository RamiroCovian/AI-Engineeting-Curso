# Clase 1 — Cliente LLM con Gemini (guía de estudio)

Arquitectura del proyecto: cada archivo tiene **una responsabilidad**.

```
Clase 1/
├── .env                    # Secretos (API key) — no subir a Git
├── config.py               # Lee .env y expone constantes
├── schemas.py              # Modelos de datos (ChatMessage, ModelResponse)
├── requirements.txt        # Dependencias pip
├── main.py                 # Punto de entrada / demo
└── clients/
    ├── base.py             # Interfaz abstracta (contrato)
    └── gemini_client.py    # Implementación concreta de Gemini
```

## Flujo de datos (de arriba hacia abajo)

```
main.py
  → crea ChatMessage (schemas.py)
  → usa GeminiClient (clients/gemini_client.py)
      → hereda de BaseLLMClient (clients/base.py)
      → usa GEMINI_API_KEY (config.py ← .env)
  → imprime ModelResponse o tokens del stream
```

## Orden recomendado de estudio

1. **schemas.py** — qué datos manejamos
2. **config.py + .env** — cómo se cargan secretos
3. **clients/base.py** — el contrato (qué debe saber hacer un cliente)
4. **clients/gemini_client.py** — cómo se habla con Gemini de verdad
5. **main.py** — cómo se orquesta todo
6. **requirements.txt** — qué librerías hacen falta

## Conceptos clave de la clase

| Concepto | Dónde se ve |
|----------|-------------|
| Pydantic / schemas | `schemas.py` |
| Variables de entorno | `.env` + `config.py` |
| Clase abstracta (ABC) | `clients/base.py` |
| Herencia / implementación | `clients/gemini_client.py` |
| Async / await | `generate`, `stream`, `main` |
| Streaming (yield) | `GeminiClient.stream` |

## Cómo correr

```bash
pip install -r requirements.txt
python main.py
```
