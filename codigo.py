from dotenv import load_dotenv
import os
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_openai import ChatOpenAI


load_dotenv()
chave_api = os.getenv("open_api_key")


mensagens = [
    SystemMessage("Traduza o texto para inglês."),
    HumanMessage("Se inscrevam no canal para aprender Python")
]

modelo = ChatOpenAI(model="gpt-4o")

modelo.invoke(mensagens)
print(Resposta)



