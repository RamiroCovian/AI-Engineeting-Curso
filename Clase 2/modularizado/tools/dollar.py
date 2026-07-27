import requests
from langchain_core.tools import tool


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
