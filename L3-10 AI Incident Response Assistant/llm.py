from dotenv import load_dotenv
import os
from langchain_ollama import OllamaLLM

load_dotenv()

model = OllamaLLM(
    model=os.getenv("MODEL_NAME"),
    temperature=0.3
)

def ask_llm(prompt):
    return model.invoke(prompt)