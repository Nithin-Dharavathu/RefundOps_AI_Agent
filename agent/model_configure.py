import os
from langchain_openai import ChatOpenAI
from langchain_groq import ChatGroq
from dotenv import load_dotenv

load_dotenv()

llm = ChatOpenAI(
    model_name=os.getenv("AZURE_OPENAI_DEPLOYMENT"),
    openai_api_base=os.getenv("AZURE_OPENAI_ENDPOINT"),
    openai_api_key=os.getenv("AZURE_OPENAI_API_KEY"),
    temperature = 0
    )

groq_llm = ChatGroq(
    model = "openai/gpt-oss-120b",
    temperature = 1
)