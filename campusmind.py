import os
from langchain_community.document_loaders import PyPDFLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma
from langchain_community.llms import Ollama


print("📚 Loading CampusMind... Please wait")


# ============ LOAD PDF DATA ============

DATA_FOLDER = "data"

documents = []

for file in os.listdir(DATA_FOLDER):
    if file.endswith(".pdf"):
        path = os.path.join(DATA_FOLDER, file)
        loader = PyPDFLoader(path)
        documents.extend(loader.load())


print("✅ PDFs Loaded:", len(documents))


# ============ SPLIT TEXT ============

splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
)

texts = splitter.split_documents(documents)

print("✅ Text Chunks:", len(texts))


# ============ CREATE EMBEDDINGS ============

embeddings = OllamaEmbeddings(model="phi")


# ============ VECTOR DATABASE ============

db = Chroma.from_documents(
    texts,
    embeddings,
    persist_directory="campusmind_db"
)

db.persist()

print("✅ Knowledge Base Ready")


# ============ LOAD LLM ============

llm = Ollama(model="phi")


# ============ MAIN FUNCTIONS ============

def ask_question(question):
    docs = db.similarity_search(question, k=3)

    context = ""
    for d in docs:
        context += d.page_content + "\n"

    prompt = f"""
    You are CampusMind AI.

    Use this data to answer:

    {context}

    Question: {question}

    Give clear answer.
    """

    return llm.invoke(prompt)


def generate_mcq(topic):

    prompt = f"""
    Generate 5 MCQs from PYQ data on topic: {topic}

    Give options A,B,C,D
    Mark correct answer.
    """

    return llm.invoke(prompt)


def find_trends():

    prompt = """
    Analyze all PYQ data.

    Find most repeated topics.
    Give top 5.
    """

    return llm.invoke(prompt)


# ============ CHAT SYSTEM ============

print("\n🎓 Welcome to CampusMind AI")
print("Type:")
print("ask  → Ask question")
print("mcq  → Generate MCQs")
print("trend → Important topics")
print("exit → Quit\n")


while True:

    cmd = input("Enter command: ").lower()

    if cmd == "ask":
        q = input("Ask your question: ")
        print("\n🧠 Answer:\n", ask_question(q))

    elif cmd == "mcq":
        t = input("Enter topic: ")
        print("\n📝 MCQs:\n", generate_mcq(t))

    elif cmd == "trend":
        print("\n📊 Trends:\n", find_trends())

    elif cmd == "exit":
        print("Bye 👋")
        break

    else:
        print("Invalid command ❌")
