import langchain
from langchain_groq import ChatGroq
from dotenv import load_dotenv
import os

load_dotenv()


query = input("Enter your query: ")
llm_model = ChatGroq(model="llama-3.3-70b-versatile")
result = llm_model.invoke(query)
print(result)