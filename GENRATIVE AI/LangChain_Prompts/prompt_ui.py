from langchain_huggingface import HuggingFaceEndpoint, ChatHuggingFace
import os
from dotenv import load_dotenv
import streamlit as st

load_dotenv()

st.header('Reasearch Tool')

user_input=st.text_input('Enter Your Prompts')

if st.button:
    st.text('Some Random text')

llm = HuggingFaceEndpoint(
    model="Qwen/Qwen3.8-27B",
    task="text-generation",
    
)

# model = ChatHuggingFace(llm=llm)

# result = model.invoke("What is the capital of India?")

# print(result.content)