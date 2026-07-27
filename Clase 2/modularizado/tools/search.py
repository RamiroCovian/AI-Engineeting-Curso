# from langchain_community.tools.tavily_search import TavilySearchResults
from langchain_tavily import TavilySearch
from config.config import TAVILY_API_KEY

herramienta_busqueda = TavilySearch(
    max_results=3,
    tavily_api_key=TAVILY_API_KEY,
    description=(
        "Busca información actualizada en internet. "
        "Usala cuando necesites datos recientes, noticias o precios. "
        "Devuelve hasta 3 resultados relevantes con sus fuentes."
    ),
)
