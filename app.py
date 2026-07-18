import streamlit as st
from dotenv import load_dotenv
from utils_.audio_processor import process_input
from core.transcribe import transcribe_all
from core.summarizer import summarize, generate_title
from core.extractor import extract_action_items, extract_key_decisions, extract_questions
from core.rag_engine import build_rag_chain, ask_question

# Load environment variables at startup
load_dotenv()

# Configure the Streamlit app layout
st.set_page_config(page_title="AI Video Assistant", page_icon="🎥", layout="wide")

st.title("🎥 AI Video Assistant")
st.caption("Process videos or local files to extract deep insights, summaries, and chat with your data using RAG.")

# Initialize session states for data persistence
if "pipeline_result" not in st.session_state:
    st.session_state.pipeline_result = None
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# --- Input Configuration Section ---
st.subheader("Configuration")
source = st.text_input(
    "Enter YouTube URL or local file path:", 
    placeholder="https://www.youtube.com/watch?v=... or paths/to/video.mp4"
).strip()

if st.button("🚀 Run Pipeline", type="primary"):
    if not source:
        st.error("Please provide a valid YouTube URL or local file path.")
    else:
        with st.spinner("Running AI pipeline... Processing audio, transcribing, and building RAG index..."):
            try:
                # Execute your modular pipeline
                chunks = process_input(source)
                transcript = transcribe_all(chunks)
                title = generate_title(transcript)
                summary = summarize(transcript)
                action_item = extract_action_items(transcript)
                decisions = extract_key_decisions(transcript)
                questions = extract_questions(transcript)
                rag_chain = build_rag_chain(transcript)

                # Store result mapping globally within the session
                st.session_state.pipeline_result = {
                    "title": title,
                    "transcript": transcript,
                    "summary": summary,
                    "action_items": action_item,
                    "key_decisions": decisions,
                    "open_questions": questions,
                    "rag_chain": rag_chain,
                }
                # Reset chat window state for a fresh pipeline run
                st.session_state.chat_history = []
                st.success("Processing complete!")
            except Exception as e:
                st.error(f"Pipeline processing failed: {str(e)}")

st.divider()

# --- Interactive Results Dashboard ---
if st.session_state.pipeline_result:
    result = st.session_state.pipeline_result
    
    st.header(f"📌 Title: {result['title']}")
    
    # Organize outputs into clean navigation tabs
    tab_insights, tab_transcript, tab_rag = st.tabs([
        "📊 Summary & Insights", 
        "📝 Full Transcript", 
        "💬 Interactive RAG Chat"
    ])
    
    with tab_insights:
        col1, col2 = st.columns(2)
        with col1:
            st.subheader("📋 Summary")
            st.write(result["summary"])
            
            st.subheader("🔑 Key Decisions")
            st.write(result["key_decisions"])
            
        with col2:
            st.subheader("✅ Action Items")
            st.write(result["action_items"])
            
            st.subheader("❓ Open Questions")
            st.write(result["open_questions"])
            
    with tab_transcript:
        st.subheader("Raw Transcription Output")
        st.text_area(
            label="Full Text", 
            value=result["transcript"], 
            height=450, 
            disabled=True
        )
        
    with tab_rag:
        st.subheader("💬 Chat with your Video Context")
        
        # Render the ongoing chat conversation history
        for message in st.session_state.chat_history:
            with st.chat_message(message["role"]):
                st.write(message["content"])
                
        # Dynamic conversational chat input box
        if question := st.chat_input("Ask a specific detail about the video content..."):
            # Display user message instantly
            with st.chat_message("user"):
                st.write(question)
            st.session_state.chat_history.append({"role": "user", "content": question})
            
            # Generate system response using your pipeline's RAG chain
            with st.chat_message("assistant"):
                with st.spinner("Searching document context..."):
                    try:
                        answer = ask_question(result["rag_chain"], question)
                        st.write(answer)
                        st.session_state.chat_history.append({"role": "assistant", "content": answer})
                    except Exception as chat_err:
                        st.error(f"Error querying RAG context: {str(chat_err)}")