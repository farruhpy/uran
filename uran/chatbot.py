import os
import logging
import asyncio
import aiohttp

from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import Chroma
from langchain.document_loaders import TextLoader
from langchain.schema import Document

from uran.config import Config, SYSTEM_INSTRUCTION, TEMPLATE_PROMPT
from openai import AzureOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI 

logger = logging.getLogger(__name__)

class URANBot:
    """URAN: Universal Retrieval-Augmented Network Chatbot"""

    def __init__(self):

        if Config.LLM_PROVIDER == "azure":
            from openai import AzureOpenAI
            self.client = AzureOpenAI(
                api_key=Config.AZURE_OPENAI_API_KEY,
                azure_endpoint=Config.AZURE_OPENAI_ENDPOINT,
                api_version=Config.AZURE_OPENAI_API_VERSION
            )
            self.use_azure = True
        elif Config.LLM_PROVIDER == "gemini":
            self.client = ChatGoogleGenerativeAI(
                model="gemini-2.0-flash-lite",
                google_api_key=Config.GEMINI_API_KEY
            )
            self.use_azure = False
        self.embeddings = HuggingFaceEmbeddings(model_name=Config.EMBEDDING_MODEL)
        self.vectordb = None
        self.use_rag = self._initialize_rag()

        self.log_file_path = "logs/conversation_log.txt"
        os.makedirs("logs", exist_ok=True)
        self.log_file = open(self.log_file_path, "a", encoding="utf-8")

        self.aiohttp_session = None
        self.conversation_history = []

    async def create_aiohttp_session(self):
        self.aiohttp_session = aiohttp.ClientSession()

    async def close_aiohttp_session(self):
        if self.aiohttp_session:
            await self.aiohttp_session.close()

    def close_log_file(self):
        if self.log_file:
            self.log_file.close()

    def _initialize_rag(self) -> bool:
        """Load documents and initialize ChromaDB for RAG"""
        try:
            if not os.path.exists(Config.TEXT_FILE_PATH):
                logger.error(f"❌ Text file not found: {Config.TEXT_FILE_PATH}")
                return False

            loader = TextLoader(Config.TEXT_FILE_PATH)
            pages = loader.load()

            os.makedirs(Config.CHROMA_DB_DIR, exist_ok=True)
            self.vectordb = Chroma.from_documents(
                pages,
                self.embeddings,
                persist_directory=Config.CHROMA_DB_DIR
            )
            logger.info(f"✅ RAG initialized with {len(pages)} documents.")
            return True
        except Exception as e:
            logger.error(f"❌ RAG init error: {e}")
            return False

    async def get_rag_context(self, query: str, user_id: str = None) -> str:
        """Retrieve relevant context from the vector database"""
        if not self.use_rag or not self.vectordb:
            return ""

        try:
            docs = self.vectordb.similarity_search(
                query,
                k=3,
                filter={"user_id": user_id} if user_id else None
            )

            formatted_context = []
            for doc in docs:
                role = doc.metadata.get("role", "unknown")
                content = doc.page_content
                if role == "user":
                    formatted_context.append(f"Savol: {content}")
                elif role == "assistant":
                    formatted_context.append(f"Javob: {content}")
                else:
                    formatted_context.append(content)

            return "\n\n".join(formatted_context)
        except Exception as e:
            logger.error(f"❌ Error retrieving RAG context: {e}")
            return ""

    async def generate_response(self, user_message: str, rag_context: str) -> str:
        """Generate a response using selected LLM provider (Azure or Gemini)"""
        try:
            self.conversation_history.append({"role": "user", "content": user_message})

            if rag_context:
                prompt_content = TEMPLATE_PROMPT.format(
                    context=rag_context, question=user_message
                )
            else:
                prompt_content = SYSTEM_INSTRUCTION + "\n" + user_message

            messages = [{"role": "system", "content": SYSTEM_INSTRUCTION}]
            messages.extend(self.conversation_history[-6:])  # so'nggi 6 ta xabar

            if self.use_azure:
                # Azure OpenAI bilan so‘rov yuborish
                response = await asyncio.to_thread(
                    self.client.chat.completions.create,
                    model=Config.AZURE_OPENAI_DEPLOYMENT_NAME,
                    messages=messages,
                    temperature=0.7,
                    max_tokens=800
                )
                ai_response = response.choices[0].message.content
            else:
                # Gemini bilan so‘rov yuborish (langchain_google_genai)
                prompt = prompt_content
                ai_response = self.client.invoke(input=prompt)
                if hasattr(ai_response, "content"):
                    ai_response = ai_response.content

            self.conversation_history.append({"role": "assistant", "content": ai_response})
            return ai_response

        except Exception as e:
            logger.error(f"❌ Error generating response: {e}")
            return "Xatolik yuz berdi."

    async def save_conversation(self, user_message: str, ai_response: str, user_id: str):
        """Store conversation in vector DB and log file"""
        if not self.use_rag or not self.vectordb:
            return

        try:
            docs = [
                Document(page_content=user_message, metadata={"role": "user", "user_id": user_id}),
                Document(page_content=ai_response, metadata={"role": "assistant", "user_id": user_id})
            ]
            self.vectordb.add_documents(docs)
            self.vectordb.persist()

            self.log_file.write(f"User: {user_message}\n")
            self.log_file.write(f"URAN: {ai_response}\n")
            self.log_file.write("-" * 40 + "\n")
            self.log_file.flush()

            logger.info("✅ Conversation saved.")
        except Exception as e:
            logger.error(f"❌ Error saving conversation: {e}")
