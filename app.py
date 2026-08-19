import os
import json
import time
import streamlit as st
from chatbot import ask_question

# Page Configuration
st.set_page_config(
    page_title="BMSCE AI Assistant — Campus Companion",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS for Modern Dark Glassmorphism Aesthetic
st.markdown("""
<style>
    @import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

    html, body, [class*="css"] {
        font-family: 'Plus Jakarta Sans', sans-serif;
    }

    .stApp {
        background: radial-gradient(circle at 50% 0%, #111a33 0%, #070b19 100%);
        color: #e2e8f0;
    }

    /* Glassmorphism Cards */
    .glass-card {
        background: rgba(15, 23, 42, 0.65);
        backdrop-filter: blur(12px);
        -webkit-backdrop-filter: blur(12px);
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 16px;
        padding: 20px;
        margin-bottom: 16px;
        box-shadow: 0 8px 32px 0 rgba(0, 0, 0, 0.37);
    }

    /* Title Styling */
    .hero-title {
        font-size: 42px !important;
        font-weight: 800;
        background: linear-gradient(135deg, #60A5FA 0%, #3B82F6 50%, #9333EA 100%);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
        margin-bottom: 4px;
    }

    .hero-subtitle {
        text-align: center;
        color: #94a3b8;
        font-size: 15px;
        margin-bottom: 20px;
    }

    /* Badge Pills */
    .badge-container {
        display: flex;
        justify-content: center;
        gap: 8px;
        flex-wrap: wrap;
        margin-bottom: 24px;
    }

    .badge-pill {
        background: rgba(59, 130, 246, 0.12);
        border: 1px solid rgba(59, 130, 246, 0.3);
        color: #93c5fd;
        padding: 4px 12px;
        border-radius: 20px;
        font-size: 12px;
        font-weight: 600;
    }

    /* Buttons */
    .stButton>button {
        background: linear-gradient(135deg, #2563eb 0%, #1d4ed8 100%);
        color: white;
        border-radius: 10px;
        border: none;
        padding: 8px 16px;
        font-weight: 600;
        transition: all 0.3s ease;
    }
    
    .stButton>button:hover {
        background: linear-gradient(135deg, #3b82f6 0%, #2563eb 100%);
        transform: translateY(-1px);
        box-shadow: 0 4px 12px rgba(37, 99, 235, 0.4);
    }

    /* Source Tags */
    .source-tag {
        font-size: 11px;
        padding: 2px 8px;
        border-radius: 6px;
        background: rgba(16, 185, 129, 0.15);
        color: #34d399;
        border: 1px solid rgba(16, 185, 129, 0.3);
        display: inline-block;
        margin-top: 6px;
    }
    
    .latency-tag {
        font-size: 11px;
        color: #94a3b8;
        float: right;
    }
</style>
""", unsafe_html=True)

# Initialize Session State
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "assistant",
            "content": (
                "👋 **Welcome to BMSCE AI Assistant!**\n\n"
                "I am your intelligent RAG-powered campus companion for **BMS College of Engineering, Bangalore**.\n\n"
                "Ask me anything about **Admissions, Entrance Cutoffs, Courses Offered, Placements, Hostels, Campus Facilities, or Student Life**!"
            ),
            "source_type": "System",
            "latency": 0.0,
            "sources": []
        }
    ]

# SIDEBAR CONFIGURATION
with st.sidebar:
    logo_path = os.path.join(os.path.dirname(__file__), "bmscelogo.png")
    if os.path.exists(logo_path):
        st.image(logo_path, use_container_width=True)
    
    st.markdown("### 🎓 **BMSCE AI Assistant**")
    st.caption("Powered by Llama-3.3-70b & FAISS RAG")
    st.markdown("---")

    # Mode Selector
    rag_mode = st.radio(
        "🧠 **Retrieval Engine Mode**",
        ["Hybrid RAG", "Local KB (FAISS)", "Live Web Search"],
        help="Hybrid RAG combines local verified vector knowledge with real-time web search."
    )

    st.markdown("---")
    st.markdown("### ⚡ **Quick Prompts**")

    quick_prompts = [
        ("🎓 Courses Offered", "What engineering and PG courses are offered at BMSCE?"),
        ("📊 Placement Stats", "What is the average placement package and top recruiters at BMSCE?"),
        ("🎯 Entrance Cutoffs", "What are the KCET and COMEDK cutoffs for CSE and ISE at BMSCE?"),
        ("🏢 Hostel & Mess", "What hostel facilities and fees are available for boys and girls?"),
        ("📍 Location & Contact", "Where is BMSCE located and who is the principal?")
    ]

    selected_prompt = None
    for label, prompt_text in quick_prompts:
        if st.button(label, use_container_width=True):
            selected_prompt = prompt_text

    st.markdown("---")
    st.markdown("### 📊 **System Metrics**")
    col_m1, col_m2 = st.columns(2)
    with col_m1:
        st.metric(label="Knowledge Chunks", value="50+")
    with col_m2:
        st.metric(label="RAG Latency", value="< 0.5s")

    st.markdown("---")
    # Action Buttons
    if st.button("🧹 Clear Chat History", use_container_width=True):
        st.session_state.messages = [st.session_state.messages[0]]
        st.rerun()

    # Export Chat
    chat_json = json.dumps(st.session_state.messages, indent=2)
    st.download_button(
        label="📥 Export Chat Log",
        data=chat_json,
        file_name="bmsce_chat_history.json",
        mime="application/json",
        use_container_width=True
    )

    st.markdown("---")
    st.caption("Developed by **Raghav Kaushal** | BMSCE")

# MAIN APP UI
st.markdown("<h1 class='hero-title'>BMSCE AI Assistant</h1>", unsafe_html=True)
st.markdown("<p class='hero-subtitle'>Retrieval-Augmented Campus Intelligence for BMS College of Engineering</p>", unsafe_html=True)

# Badges
st.markdown("""
<div class='badge-container'>
    <span class='badge-pill'>🏛️ Est. 1946</span>
    <span class='badge-pill'>🌟 NAAC A++ (3.83 CGPA)</span>
    <span class='badge-pill'>🎓 Autonomous VTU</span>
    <span class='badge-pill'>💼 50+ LPA Highest Placement</span>
    <span class='badge-pill'>🔬 15+ Accredited Depts</span>
</div>
""", unsafe_html=True)

# Display Chat Messages
for msg in st.session_state.messages:
    avatar = "🤖" if msg["role"] == "assistant" else "👤"
    with st.chat_message(msg["role"], avatar=avatar):
        st.markdown(msg["content"])
        
        # Metadata display for assistant
        if msg["role"] == "assistant" and msg.get("source_type") != "System":
            st.markdown(
                f"<div style='margin-top: 8px;'>"
                f"<span class='source-tag'>Source: {msg.get('source_type', 'RAG')}</span>"
                f"<span class='latency-tag'>⏱️ {msg.get('latency', 0)}s</span>"
                f"</div>",
                unsafe_html=True
            )
            
            # Expandable sources
            sources = msg.get("sources", [])
            if sources:
                with st.expander("🔍 View Retrieved Citation Sources"):
                    for src in sources:
                        if src.startswith("http"):
                            st.markdown(f"- [{src}]({src})")
                        else:
                            st.markdown(f"- {src}")

# Handle User Input (via Form / Chat Input / Quick Prompt)
prompt_input = st.chat_input("Ask any question about BMSCE (e.g. cutoffs, placements, hostels)...")

user_query = selected_prompt or prompt_input

if user_query:
    # Append user message
    st.session_state.messages.append({"role": "user", "content": user_query})
    
    with st.chat_message("user", avatar="👤"):
        st.markdown(user_query)
        
    with st.chat_message("assistant", avatar="🤖"):
        with st.spinner("Retrieving knowledge base & generating answer..."):
            response_data = ask_question(user_query, mode=rag_mode)
            
            st.markdown(response_data["answer"])
            
            st.markdown(
                f"<div style='margin-top: 8px;'>"
                f"<span class='source-tag'>Source: {response_data['source_type']}</span>"
                f"<span class='latency-tag'>⏱️ {response_data['latency']}s</span>"
                f"</div>",
                unsafe_html=True
            )
            
            if response_data["sources"]:
                with st.expander("🔍 View Retrieved Citation Sources"):
                    for src in response_data["sources"]:
                        if src.startswith("http"):
                            st.markdown(f"- [{src}]({src})")
                        else:
                            st.markdown(f"- {src}")
                            
            # Append assistant message
            st.session_state.messages.append({
                "role": "assistant",
                "content": response_data["answer"],
                "source_type": response_data["source_type"],
                "latency": response_data["latency"],
                "sources": response_data["sources"]
            })