from dotenv import load_dotenv
from data_base.db import historial
from langchain.agents import create_agent
from tools.search import herramienta_busqueda
from tools.calculator import calculadora
from tools.dollar import cotizacion_dolar
from model.gemini import llm

# ── Carga variables de entorno ───────────────────────────────────────────────
load_dotenv()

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
