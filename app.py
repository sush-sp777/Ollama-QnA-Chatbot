from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_community.llms import Ollama
import streamlit as st

import os
from dotenv import load_dotenv
load_dotenv()

#langsmith tracking
os.environ["LANGCHAIN_API_KEY"]=os.getenv("LANGCHAIN_API_KEY")
os.environ["LANGCHAIN_TRACING_V2"]="true"
os.environ["LANGCHAIN_PROJECT"]="Q&A Chatbot with ollama"

#prompt template
prompt=ChatPromptTemplate.from_messages([
      ("system", "you are a helpful assistant please response to user queries."),
      ("human","Question: {Question}")
])


def generate_response(Question,engine,temperature,max_tokens):
    
    llm=Ollama(model=engine,temperature=temperature,num_predict=max_tokens)
    output_parser=StrOutputParser()
    chain=prompt|llm|output_parser
    answer=chain.invoke({'Question': Question})
    return answer

# Title of App
st.title("Q&A Chatbot with Ollama")

# dropdown to select various groq models
engine=st.sidebar.selectbox("Select an ollamma model",["gemma3:1b"])

# adjust response parameter
temperature=st.sidebar.slider("Temperature",min_value=0.0, max_value=1.0,value=0.7)
max_tokens=st.sidebar.slider("Max Tokens",min_value=50,max_value=1000,value=150)

# main inference for user input
st.write("Go ahead and ask any question")
user_input=st.text_input("You")

if user_input:
    response=generate_response(user_input,engine,temperature,max_tokens)
    st.write(response)
else: 
    st.write("Please provide the query")


