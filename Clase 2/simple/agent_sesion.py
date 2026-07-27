import os
import re
import requests
from dotenv import load_dotenv
from data_base.db import historial

# ── LangChain 1.0 — imports actualizados ────────────────────────────────────
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.tools import tool
from langchain.agents import create_agent  # ← nuevo en LangChain 1.0

#   reemplaza create_react_agent + AgentExecutor

# ── Carga variables de entorno ───────────────────────────────────────────────
load_dotenv()
# Para usar GROQ
from langchain_groq import ChatGroq


from langchain_community.tools.tavily_search import TavilySearchResults

herramienta_busqueda = TavilySearchResults(
    max_results=3,
    description=(
        "Busca información actualizada en internet. "
        "Usala cuando necesites datos recientes, noticias o precios. "
        "Devuelve hasta 3 resultados relevantes con sus fuentes."
    ),
)


# ==============================================================================
# 2. HERRAMIENTA: CALCULADORA CUSTOM
# ==============================================================================
# @tool convierte una función Python normal en una herramienta LangChain.
# REGLA DE ORO: el docstring es lo que el LLM lee para decidir cuándo usarla.
# Si el docstring es vago, el agente no la va a invocar correctamente.
# ==============================================================================


@tool
def calculadora(expresion: str) -> str:
    """
    Evalúa expresiones matemáticas y devuelve el resultado numérico.
    Soporta: suma (+), resta (-), multiplicación (*), división (/),
    potencia (**) y módulo (%).
    Ejemplos válidos: '15 * 1200', '(500 + 300) / 4', '2 ** 10'.
    SOLO para cálculos numéricos, no para texto.
    """
    try:
        # Sanitizamos: solo caracteres matemáticos permitidos.
        # Esto evita que alguien inyecte código arbitrario via eval().
        expresion_limpia = re.sub(r"[^0-9+\-*/().% \t]", "", expresion)

        if not expresion_limpia.strip():
            return "Error: la expresión no contiene operaciones matemáticas válidas."

        # eval() con __builtins__ vacío como medida de seguridad adicional
        resultado = eval(expresion_limpia, {"__builtins__": {}}, {})
        return f"Resultado de '{expresion_limpia}': {resultado}"

    except ZeroDivisionError:
        return "Error: división por cero."
    except Exception as e:
        return f"Error al evaluar la expresión: {str(e)}"


# ==============================================================================
# 3. HERRAMIENTA: COTIZACIÓN DEL DÓLAR EN PESOS ARGENTINOS
# ==============================================================================
# API pública argentina sin autenticación: https://dolarapi.com
# GET https://dolarapi.com/v1/dolares
# Tipos: oficial, blue, bolsa (MEP), contadoconliqui (CCL),
#         mayorista, cripto, tarjeta
# ==============================================================================


@tool
def cotizacion_dolar(tipo: str = "todos") -> str:
    """
    Consulta la cotización actual del dólar en pesos argentinos (ARS).
    Parámetro 'tipo': 'oficial', 'blue', 'bolsa', 'contadoconliqui',
    'mayorista', 'cripto', 'tarjeta', o 'todos' para ver todas.
    Usala cuando pregunten por el precio del dólar en Argentina.
    """
    url = "https://dolarapi.com/v1/dolares"

    try:
        respuesta = requests.get(url, timeout=10)
        respuesta.raise_for_status()
        datos = respuesta.json()
    except requests.exceptions.Timeout:
        return "Error: la API tardó demasiado en responder."
    except requests.exceptions.RequestException as e:
        return f"Error al conectar con la API del dólar: {str(e)}"

    tipo_lower = tipo.lower().strip()

    if tipo_lower == "todos":
        lineas = ["📊 Cotizaciones del dólar en Argentina (ARS):\n"]
        for d in datos:
            nombre = d.get("nombre", "Desconocido")
            compra = d.get("compra", "N/D")
            venta = d.get("venta", "N/D")
            lineas.append(f"  • {nombre}: Compra ${compra} | Venta ${venta}")
        return "\n".join(lineas)
    else:
        for d in datos:
            nombre = d.get("nombre", "").lower()
            casa = d.get("casa", "").lower()
            if tipo_lower in nombre or tipo_lower in casa:
                compra = d.get("compra", "N/D")
                venta = d.get("venta", "N/D")
                return (
                    f"💵 Dólar {d.get('nombre')} — "
                    f"Compra: ${compra} ARS | Venta: ${venta} ARS"
                )
        return (
            f"No se encontró el tipo '{tipo}'. "
            f"Tipos válidos: oficial, blue, bolsa, contadoconliqui, "
            f"mayorista, cripto, tarjeta."
        )


# ==============================================================================
# 4. CONFIGURACIÓN DEL LLM (Gemini 2.0 Flash)
# ==============================================================================
# temperature=0 → respuestas deterministas, esencial para agentes:
# necesitamos que Gemini sea predecible al elegir herramientas, no creativo.
# ==============================================================================

llm = ChatGoogleGenerativeAI(
    # model="gemini-2.0-flash",
    model="gemini-2.5-flash",
    temperature=0,
    google_api_key=os.getenv("GOOGLE_API_KEY"),
)
"""
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=os.getenv("GROQ_API_KEY")
)"""


herramientas = [herramienta_busqueda, calculadora, cotizacion_dolar]

agente = create_agent(
    model=llm,
    tools=herramientas,
)


# ==============================================================================
# 6. FUNCIÓN DE CONSULTA Y LOOP INTERACTIVO
# ==============================================================================


def consultar(pregunta: str):

    historial.append({"role": "user", "content": pregunta})

    resultado = agente.invoke({"messages": historial})

    respuesta = resultado["messages"][-1].content

    historial.append({"role": "assistant", "content": respuesta})

    return respuesta


def main():
    print("=" * 60)
    print("🤖 Agente LangChain 1.0 + Gemini 2.0 Flash")
    print("   Tools: Búsqueda web | Calculadora | Dólar ARS")
    print("=" * 60)
    print("Escribí 'salir' para terminar.\n")

    while True:
        pregunta = input("Vos: ").strip()

        if not pregunta:
            continue
        if pregunta.lower() in ("salir", "exit", "quit"):
            print("¡Hasta luego!")
            break

        print("\n⏳ Pensando...\n")
        try:
            respuesta = consultar(pregunta)
            print(f"\n🤖 Agente: {respuesta}\n")
            print("-" * 60)
        except Exception as e:
            print(f"\n❌ Error: {e}\n")


if __name__ == "__main__":
    main()
