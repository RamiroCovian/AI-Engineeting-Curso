from langchain_openai import ChatOpenAI
from langchain_core.tools import tool
from langchain.agents import create_agent


# 1- Creamos herramientas
# @tool Convierte una funcion en una herramienta LangChain.
# REGLA DE ORO: el docstring es lo que el LLM lee para decidir cuando usarla.
# Si el docstring es vago, el agente no la va a invocar correctamente.
@tool
def sumar(int) -> int:
    """Especie de prompt para que el LLM sepa cuando usar la herramienta."""


# 2- Listar herramientas
toolsList = [
    sumar,
]

# 3- Seleccionamos el modelo
model = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.3,
)

# 4- Creamos un agente
agent = create_agent(
    model=model, tools=toolsList, system_prompt="Eres un asistente experto ..."
)

result = agent.invoke()

print(result)
