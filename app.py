# app.py

import streamlit as st
from forgetting_engine import ForgettingEngine
from memory_graph import create_memory_graph

st.set_page_config(
    page_title="The Forgetting AI",
    page_icon="🧠",
    layout="wide"
)

st.markdown("""
    <style>
    .stApp {
        background: linear-gradient(135deg, #0f0c29, #302b63, #24243e);
        color: white;
    }
    .main-header {
        font-size: 3rem;
        background: linear-gradient(90deg, #00d2ff, #3a7bd5);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        text-align: center;
    }
    .sub-header {
        text-align: center;
        color: #888;
        font-style: italic;
    }
    </style>
""", unsafe_allow_html=True)

if 'engine' not in st.session_state:
    st.session_state.engine = ForgettingEngine()
    st.session_state.messages = []
    st.session_state.memory_state = []

st.markdown('<h1 class="main-header">🧠 The Forgetting AI</h1>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">"Intelligent Amnesia - Because forgetting is a feature"</p>', unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🎛️ Memory Controls")
    
    memory_level = st.selectbox(
        "Memory Mode",
        ["Full Memory", "Partial Forget", "Complete Forget"]
    )
    
    topic = st.text_input("Topic to forget (optional)", placeholder="e.g., my birthday, project details")
    
    if st.button("🗑️ Force Forget", use_container_width=True):
        st.session_state.engine.add_to_memory(topic or "unnamed topic", "none")
        st.success(f"Forgot about: {topic or 'unnamed topic'}")
        st.rerun()
    
    if st.button("🔄 Reset Everything", use_container_width=True):
        st.session_state.engine = ForgettingEngine()
        st.session_state.messages = []
        st.session_state.memory_state = []
        st.rerun()
    
    st.markdown("---")
    st.markdown("### 📊 Memory Stats")
    if st.session_state.engine.memory_state:
        total = len(st.session_state.engine.memory_state)
        full = sum(1 for m in st.session_state.engine.memory_state if m['memory_level'] == 'full')
        partial = sum(1 for m in st.session_state.engine.memory_state if m['memory_level'] == 'partial')
        none = sum(1 for m in st.session_state.engine.memory_state if m['memory_level'] == 'none')
        st.metric("Total Memories", total)
        st.metric("Remembered", f"{full} 🟢")
        st.metric("Partially Forgotten", f"{partial} 🟡")
        st.metric("Completely Forgotten", f"{none} 🔴")

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask me anything, and I might forget it..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)
    
    with st.chat_message("assistant"):
        with st.spinner("Thinking... and forgetting..."):
            level_map = {
                "Full Memory": "full",
                "Partial Forget": "partial",
                "Complete Forget": "none"
            }
            
            response = st.session_state.engine.generate_response(
                prompt,
                memory_level=level_map[memory_level],
                topic=topic if topic else None
            )
            
            st.markdown(response)
            
            if topic:
                st.session_state.engine.add_to_memory(
                    topic,
                    level_map[memory_level]
                )
    
    st.session_state.messages.append({"role": "assistant", "content": response})

if st.session_state.engine.memory_state:
    st.markdown("---")
    st.markdown("## 🧠 Memory Timeline")
    fig = create_memory_graph(st.session_state.engine.memory_state)
    st.plotly_chart(fig, use_container_width=True)

st.markdown("---")
st.markdown("""
    <div style="text-align: center; color: #666; font-size: 0.8rem;">
    Built for Moonshot Hackathon 2026 | #IntelligentAmnesia
    </div>
""", unsafe_allow_html=True)