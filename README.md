# LLM Document Analysis System 🚀

An AI-powered RAG (Retrieval-Augmented Generation) system that allows you to "chat" with your PDF documents. This tool uses LangChain, OpenAI, and FAISS to extract information and provide context-aware answers to your questions.

## 🛠️ Tech Stack
* **Language:** Python 3.13
* **LLM:** OpenAI GPT-4o / GPT-3.5
* **Vector Database:** FAISS (Facebook AI Similarity Search)
* **Framework:** LangChain
* **Environment Management:** python-dotenv

## 📁 Project Structure
* `src/ingest.py`: Processes PDFs, splits text into chunks, and creates the FAISS index.
* `src/query.py`: The user interface for asking questions against the indexed data.
* `src/utils.py`: Helper functions for environment and API configuration.
* `faiss_index/`: Local storage for your processed document embeddings.

## 🚀 Getting Started

### 1. Clone the repository
```bash
git clone [https://github.com/marvinmckinneyii0/llm-document-analysis.git](https://github.com/marvinmckinneyii0/llm-document-analysis.git)
cd llm-document-analysis
