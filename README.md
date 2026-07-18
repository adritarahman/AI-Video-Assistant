# AI-Video-Assistant
An end-to-end, Streamlit-based AI pipeline that processes YouTube videos and local media files to extract deep insights, structured summaries, and allows you to chat directly with the video context using Retrieval-Augmented Generation (RAG).
## ✨ Features

* **Universal Input Processing:** Automatically detects and handles both YouTube URLs and local audio/video media files.
* **Standardized Audio Pipeline:** Converts multi-channel media down to optimal speech-to-text specs (16kHz Mono WAV) to maximize inference accuracy.
* **Defensive Chunking:** Intelligently splits long audio tracking into manageable 10-minute segments to handle processing safely within limited runtime memory.
* **Automated Transcription:** High-accuracy transcription leveraging memory-cached open-source sequence processing.
* **Insight Extraction:** Automatically generates:
  * 📌 Smart Titles
  * 📋 Comprehensive Summaries
  * ✅ Action Items
  * 🔑 Key Decisions
  * ❓ Open Questions
* **Interactive RAG Chat:** Ask specific questions about the meeting, lecture, or video, and get context-aware answers instantly.
* **Modern UI:** Clean, multi-tab Streamlit interface with session persistence for an optimal user experience.
## 📂 Project Structure

```text
📦 AI-Video-Assistant
 ┣ 📂 core
 ┃ ┣ 📜 extractor.py      # Logic for action items, decisions, and questions
 ┃ ┣ 📜 rag_engine.py     # RAG chain building and querying
 ┃ ┣ 📜 summarizer.py     # Summary and title generation
 ┃ ┗ 📜 transcribe.py     # Audio-to-text processing
 ┣ 📂 utils_
 ┃ ┗ 📜 audio_processor.py # Input handling (YouTube/Local) and chunking
 ┣ 📜 .env.example        # Environment variables template
 ┣ 📜 app.py              # Streamlit UI entry point
 ┣ 📜 main.py             # CLI version of the pipeline
 ┣ 📜 requirements.txt    # Python dependencies
 ┗ 📜 README.md
🚀 Getting Started
1. Clone the Repository
2. Set Up a Virtual Environment (Recommended)
Bash
python -m venv venv
source venv/bin/activate  # On Windows use `venv\Scripts\activate`
3. Install Dependencies
Bash
pip install -r requirements.txt
4. Configure Environment Variables
Create a .env file in the root directory and add your API keys (e.g., OpenAI, Hugging Face, or whichever providers power your core modules):

Code snippet
# .env
OPENAI_API_KEY=your_api_key_here
WHISPER_MODEL=small            # Options: tiny, base, small, medium, large
# Add other necessary keys here
5. Run the Application
To launch the Streamlit UI:

Bash
streamlit run app.py
To run the CLI version:

Bash
python main.py
🛠️ Tech Stack
Frontend: Streamlit

Media Handling: yt-dlp (YouTube downloading) & pydub (Audio formatting and chunking)

Speech-to-Text: OpenAI Whisper (Local transformer-based audio transcription)

Backend Machine Learning: PyTorch & Hugging Face

Orchestration & RAG Framework: LangChain
