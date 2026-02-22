from dotenv import load_dotenv
from langchain_community.vectorstores import FAISS
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

load_dotenv()

# Load embeddings + vector store
embeddings = OpenAIEmbeddings()
db = FAISS.load_local(
    "faiss_index",
    embeddings,
    allow_dangerous_deserialization=True
)

llm = ChatOpenAI(model="gpt-4o-mini")

def answer_question(query: str) -> str:
    #1) Retrieve the most relevant from FAISS
    docs = db.similarity_search(query, k=4)
    context = "\n\n".join(d.page_content for d in docs)

    #2) Build a prompt like Retrieval1QA would 
    prompt = f"""
You are a helpful assistant answering questions about a document.

Use ONLY the information in the context below.
If the answer is not in the context, say you don't know.

Context:
{context}

Question: {query}

Answer:""".strip()
    
    #3) Ask the LLM
    response = llm.invoke(prompt)
    return response.content

if __name__ == "__main__":
    while True:
        user_q = input("Ask a question (or type 'exit'):")
        if user_q.lower() == "exit":
            break
        answer = answer_question(user_q)
        print("\n--- Answer ---")
        print(answer)
        print("----------------")