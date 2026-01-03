from dotenv import load_dotenv
import os
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain.chat_models import ChatOpenAI


load_dotenv()
chave_api = os.getenv("open_api_key")


mensagens = [
    SystemMessage("Traduza o texto para inglês."),
    HumanMessage("Se inscrevam no canal para aprender Python")
]

modelo = ChatOpenAI(model="gpt-3.5-turbo", temperature=0, openai_api_key=chave_api)

modelo.invoke(mensagens)
print('Resposata')



