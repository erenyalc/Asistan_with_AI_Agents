"""
Problem tanımı:
Gemini 2.5 ile multi-tool bir AI aracı geliştirmek.
Ajan, kullanıcının isteklerini anlayıp isteğe göre uygun aracı seçecek. (Tool-call)
Langchain yapısı ile farklı tool'lara sahip olacak.
-RAG: belge ile konuşma
-Calculator: matematiksel işlem çözme
-Discount Tool: Ürün fiyatı üzerinden indirim yapma
-Web Search (serpAPI): İnternetten bilgi çekme
-Memory: Konuşma geçmişi oluşturma

Teknolojiler:
-LLM: Gemini 2.5 flash
-Framework: langchain
-Vektör veri tabanı: FAISS
-Embedding modeli: LaBSE
-API ve arayüz: streamlit
-web search: serAPI
-dotenv
-requests

Tool'lar:
-RAG tool
-Discount Tool
-Calculator
-Web Search Tool
-Memory

pip install langchain langchain-google-genai google-generativeai langchain-community faiss-cpu python-dotenv serpapi streamlit google-search-results pypdf sentence-transformers fastapi uvicorn requests

"""
import os
from dotenv import load_dotenv
from langchain_classic.agents import initialize_agent, AgentType
from langchain_community.utilities import SerpAPIWrapper
from langchain_classic.memory import ConversationBufferMemory
from langchain_classic.tools import Tool
from langchain_google_genai import ChatGoogleGenerativeAI

#Custom Tools
from tools.calculator_tool import calculator_tool
from tools.custom_discount_tool import discount_tool
from tools.rag_tool import create_rag_tool

load_dotenv()
Google_API_Key = os.getenv("Google_API_Key")
Serp_API_Key = os.getenv("Serp_API_Key")

#LLM yapılandırması
llm = ChatGoogleGenerativeAI(
    model = "gemini-2.5-flash",
    temprature = 0.7,
    google_api_key = Google_API_Key
)



#T1 (Genel web araması)
search = SerpAPIWrapper(serpapi_api_key= Serp_API_Key)

#T2 (Geçmiş konuşma hafızası)
memory = ConversationBufferMemory(memory_key="chat_history", return_messages= True)

#T3 (matematiksel işlemler)

#T4 (İndirim hesaplayıcı)

#T5 (RAG)
rag_tool = create_rag_tool("data/Musteri_Destek_SSS.pdf", llm)

#Tool List
tools = [Tool(name = "SearchTool", func = search.run, description= "Web Araması yapar."),
         calculator_tool,
         discount_tool,
         rag_tool]

#Ajan oluşturma (zero shot react)
agent = initialize_agent(
    tools = tools,
    llm = llm,
    agent_type = AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose = True,
    handle_parsing_errors = True
)

"""
#örnek
if __name__ == "__main__":
    print("Ajan hazır")

    while True:
        user_input = input("Siz:")
        if user_input.lower() in ["q"]:
            break

        chat_history = "\n".join(
            [f"Kullanıcı {msg.content}" if msg.type == "human" else f"Asistan: {msg.content}" for msg in memory.chat_memory.messages]
        )
        prompt_with_memory = f"{chat_history}\nKullanıcı: {user_input}\nAsistan:"
        response = agent.run(prompt_with_memory)

        #yanıtı hafızaya kaydet
        memory.chat_memory.add_user_message(user_input)
        memory.chat_memory.add_ai_message(response)
        print(f"Ajan: {response}\n")
"""
"""
Merhaba, sen kimsin?
Bana 15*2*(3+5)'in cevabını verebilir misin?
Telefon satmak istiyorum. Telefonun fiyatı 100 tl. Bana indirim uygula.
Bugün Ankara'da hava kaç derece?
Ben bir ürün aldım geri iade edebilir miyim?
Şimdiye kadar seninle ne konuştuk?
"""