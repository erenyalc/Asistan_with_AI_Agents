# Asistan_with_AI_Agents
Multi tool içeren bir AI aracıdır.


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
