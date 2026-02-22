import os
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()

# --- REPLACEMENT STARTS HERE ---
base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
pdf_path = os.path.join(base_dir, "data", "documents", "sample.pdf")

print(f"DEBUG: Looking for PDF at: {pdf_path}") 

# Load document
loader = PyPDFLoader(pdf_path)
documents = loader.load()
# -------------------------------
if not documents or len(documents[0].page_content.strip()) == 0:
    print("❌ ERROR: No text found in PDF. Is it a scanned image or empty?")
    exit()
else:
    print(f"✅ Success: Loaded {len(documents)} pages.")

# Split into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

docs = text_splitter.split_documents(documents)

# Create embeddings + vector store
embeddings = OpenAIEmbeddings()
db = FAISS.from_documents(docs, embeddings)

# Save index
db.save_local("faiss_index")

print("Index created successfully.")


