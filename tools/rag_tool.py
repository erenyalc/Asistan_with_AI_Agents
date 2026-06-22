"""
Bilgi getirme işlemi
Musteri_Destek_SSS.pdf
"""

import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from langchain_classic.chains.conversational_retrieval.base import ConversationalRetrievalChain #ConversationalRetrievalChain hata verebilir bakacağız
from langchain.tools import tool
from langchain_community.embeddings import HuggingFaceBgeEmbeddings

def create_rag_tool(pdf_path: str, llm):
    """
    PDF'i yükler FAISS ile arama yapılabilir hale getirir.
    Musteri_Destek_SSS.pdf kullanılıyor.
    """
    print("RAG başlatıldı.")

    loader = PyPDFLoader(pdf_path)
    documents = loader.load()

    splitter = RecursiveCharacterTextSplitter(
        chunk_size = 1000,
        chunk_overlap = 150
    )
    texts = splitter.split_documents(documents)

#embedding
    embeddings = HuggingFaceBgeEmbeddings(model_name = "sentence-transformers/LaBSE")
#FAISS
    db = FAISS.from_documents(texts, embeddings)
    retriever = db.as_retriever(search_kwargs = {"k":3})
#rag zinciri
    rag_chain = ConversationalRetrievalChain.from_llm(
        llm = llm,
        retriever = retriever,
        return_source_document = False
    )

    #tool fonks.
    def rag_query(query: str):
        """
        Soruya göre PDF'ten en alakalı bilgiyi getirir.
        """
        response = rag_chain.run({"question":query, "chat_history": []})
        return f"Belgede bulunan bilgi: {response}"
    
    return tool(
        name = "RAGTool",
        func = rag_query,
        description= "Müşteri destek SSS belgesinden bilgi araması yapılır."
    )
