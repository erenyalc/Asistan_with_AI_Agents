"""
ask endpoint
"""

import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from dotenv import load_dotenv
from langchain_classic.agents import initialize_agent, AgentType
from langchain_community.utilities import SerpAPIWrapper
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.tools import Tool
from langchain_google_genai import ChatGoogleGenerativeAI
from tools.custom_discount_tool import discount_tool
from tools.calculator_tool import calculator_tool
from tools.rag_tool import create_rag_tool

load_dotenv()
google_api_key = os.getenv("Google_API_Key")
serp_api_key = os.getenv("Serp_API_Key")

#llm yapılandırılması
llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temprature = 0.7,
    google_api_key = google_api_key
)

#T1:Serpapi
search = SerpAPIWrapper(serp_api_key = serp_api_key)

#T2:Matematiksel işlemler

#T3:Custom İndirim Hesaplayıcı

#T4:RAG
rag_tool = create_rag_tool("data/Musteri_Destek_SSS.pdf", llm)

tools = [Tool(name = "SearchTool", func = search.run, description= "Web Araması yapar."),
         calculator_tool,
         discount_tool,
         rag_tool]

user_memories = {}
def get_user_memory(user_id: str):
    if user_id not in user_memories:
        user_memories[user_id] = ConversationBufferMemory(memory_key="chat_history", return_messages=True)
    return user_memories[user_id]

#fastapi yapılandırması
app = FastAPI(title = "Gemini Çok Araçlı AI Agent API", version= "1.0")

class UserRequest(BaseModel):
    user_id: str
    message: str

@app.post("/ask")
async def ask_agent(request: UserRequest):
    user_id = request.user_id
    user_input = request.message

    memory = get_user_memory(user_id)

    chat_history = "/n".join(
        [f"Kullanıcı: {msg.content}" if msg.type == "Human" else f"Asistan: {msg.content}" for msg in memory.chat_memory.messages]
    )

    prompt_with_memory = f"{chat_history}\nKullanıcı: {user_input}\nAsistan:"

    #ajan

    agent = initialize_agent(
        tools = tools,
        llm = llm,
        agent_type = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose = True,
        handle_parsing_errors = True
    )
    try:
        response = agent.run(prompt_with_memory)
    except Exception as e:
        raise HTTPException(status_code= 500, detail= str(e))
    

    memory.chat_memory.add_user_message(user_input)
    memory.chat_memory.add_ai_message(response)
    return {"user_id": user_id, "response": response}