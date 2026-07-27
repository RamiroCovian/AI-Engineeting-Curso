from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser


model = ChatOpenAI(model="gpt-4o-mini")

prompt = ChatPromptTemplate(
    [
        ("system", f"Eres un experto en ..."),
        ("human", "Explica brevemente que es ..."),
    ]
)

parser = StrOutputParser()

chain = prompt | model | parser

result = chain.invoke({})
print(result)
