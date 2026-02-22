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

### 2. Configure API Keys
Create a file named `.env` in the root directory and add your OpenAI credentials:
```env
OPENAI_API_KEY=your_api_key_here

---

### 📦 Step 3: Dependency Installation
People need to know how to install the "Tech Stack" you listed. Since you have a `requirements.txt` file, they just need the command to run it.

**Add this to your README:**
```markdown
### 3. Install Dependencies
It is recommended to use a virtual environment. Run the following to install all required libraries:

---

### 🏃 Step 4: Execution Instructions
Finally, people need to know the order of operations: **Ingest** first, then **Query**.

**Add this to your README:**
```markdown
### 4. Usage
1. **Ingest Documents:** Place your PDFs in the `data/documents/` folder, then run:
   ```powershell
   python src/ingest.py

2. **Ask Questions: Once the index is created, run the query script to chat with your data:

python src/query.py
```powershell
pip install -r requirements.txt
