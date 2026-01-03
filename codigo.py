from dotenv import load_dotenv
import os
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage


load_dotenv()
chave_api = os.getenv("open_api_key")


