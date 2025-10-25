# recommender.py
from typing import List
from langchain_core.retrievers import BaseRetriever
from langchain_core.runnables import RunnablePassthrough, RunnableLambda
from langchain_groq import ChatGroq
from utils.logger import get_logger
from src.prompt_template import get_anime_prompt

logger = get_logger(__name__)

class AnimeRecommender:
    def __init__(self, retriever: BaseRetriever, api_key: str, model_name: str):
        self.llm = ChatGroq(api_key=api_key, model=model_name, temperature=0)
        self.prompt = get_anime_prompt()
        self.retriever = retriever

        def format_docs(docs):
            return "\n".join(doc.page_content for doc in docs)

        # Create the RAG chain (retriever is a Runnable)
        self.chain = (
            {
                "context": self.retriever | RunnableLambda(format_docs),
                "question": RunnablePassthrough(),
            }
            | self.prompt
            | self.llm
        )

    def get_recommendation(self, query: str):
        try:
            logger.info("[DEBUG] Invoking RAG chain...")
            response = self.chain.invoke(query)
            logger.info("[DEBUG] Response received:", response)
            return response.content if hasattr(response, "content") else response
        except Exception as e:
            logger.info(f"Error in get_recommendation: {str(e)}")
            raise
