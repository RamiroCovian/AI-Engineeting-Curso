import re
from langchain_core.tools import tool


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
