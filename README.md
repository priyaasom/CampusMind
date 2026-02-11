# CampusMind AI Assistant

**CampusMind** is an intelligent AI-powered chatbot designed to assist students, faculty, and staff by providing instant and accurate information related to college activities, academics, and administration. It leverages a local LLM (Phi via Ollama) and LangChain for offline functionality and can later be extended to online AI models.

---

## 🔹 Features

- **Ask Questions**: Students can ask academic questions and get answers based on PYQ (Previous Year Questions) PDFs.  
- **MCQ Generator**: Generate multiple-choice questions for specific topics from the PYQs.  
- **Trend Analysis**: Find the most frequently asked topics across all PYQs.  
- **YouTube Suggestions**: Suggest relevant YouTube tutorial videos for any topic.  
- **Offline & Online Ready**: Currently works offline using Phi model. Can be extended to online models (OpenAI/Gemini) in future.  

---

## 🔹 Project Structure

CampusMind/
├─ campusmind.py # Main AI program
├─ DATA/ # Folder for your PYQ PDFs (private)
├─ venv/ # Python virtual environment (ignored by Git)
├─ campusmind_db/ # Local vector database (auto-generated)
├─ .gitignore # Prevents PDFs and venv from being uploaded
└─ README.md # This file


>  Note: Keep your PDFs in the `DATA/` folder. They are not included in the repository for privacy.

---

## 🔹 Installation & Setup

1. Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/CampusMind.git
cd CampusMind
Create a virtual environment:

python -m venv venv
Activate the virtual environment:

Windows CMD:

venv\Scripts\activate
Install required libraries:

pip install langchain chromadb pypdf ollama streamlit sentence-transformers
Place your PYQ PDFs in the DATA/ folder.

🔹 Running CampusMind
With the virtual environment activated, run:

python campusmind.py
You will see:

 Welcome to CampusMind AI
Type:
ask  → Ask question
mcq  → Generate MCQs
trend → Important topics
video → Suggest YouTube videos
exit → Quit
Commands:

ask → Ask a question

mcq → Generate MCQs for a topic

trend → Show top 5 frequently asked topics

video → Suggest YouTube tutorials for a topic

exit → Quit CampusMind

🔹 How It Works
CampusMind uses RAG (Retrieval-Augmented Generation):

PDFs are loaded and split into smaller chunks.

Chunks are converted into embeddings using Phi (local LLM).

Stored in a vector database (ChromaDB).

When a student asks a question, the system finds the most relevant chunks and generates an answer.

No retraining is done. The model dynamically reads your data.

🔹 Future Improvements
Integrate online AI models (OpenAI / Gemini) for more accurate answers.

Add user interface with Streamlit for web-based access.

Support more document types (Word, Excel, PPT).

Deploy as a college-wide assistant for students and faculty.

🔹 License
This project is open for personal and educational use. PDFs are kept private and should not be uploaded to the repository.

🔹 Contact
Developed by Priya Som.
For queries or contributions, reach out via GitHub.
