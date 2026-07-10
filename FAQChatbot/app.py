import streamlit as st
import pandas as pd
import time

from chatbot import get_response, get_memory


# ==========================================
# Page Configuration
# ==========================================

st.set_page_config(
    page_title="AI FAQ Chatbot Pro",
    page_icon="🤖",
    layout="wide",
    initial_sidebar_state="expanded"
)


# ==========================================
# Custom CSS
# ==========================================

st.markdown("""
<style>

.main{
    background:#0f172a;
}

.stApp{
    background:linear-gradient(135deg,#020617,#0f172a,#111827);
}

.title{
    text-align:center;
    color:white;
    font-size:42px;
    font-weight:bold;
}

.subtitle{
    text-align:center;
    color:#CBD5E1;
    font-size:18px;
    margin-bottom:25px;
}

.metric-card{
    background:#1E293B;
    padding:18px;
    border-radius:15px;
    text-align:center;
    color:white;
    border:1px solid #334155;
}

.chat-user{
    background:#2563EB;
    padding:15px;
    border-radius:15px;
    color:white;
    margin-bottom:10px;
}

.chat-ai{
    background:#1E293B;
    padding:15px;
    border-radius:15px;
    color:white;
    margin-bottom:20px;
}

.small{
    color:#94A3B8;
    font-size:14px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# Session State
# ==========================================

if "messages" not in st.session_state:
    st.session_state.messages = []

if "history" not in st.session_state:
    st.session_state.history = []



# ==========================================
# Header
# ==========================================

st.markdown(
    """
<div class="title">
🤖 AI FAQ Chatbot Pro
</div>
""",
    unsafe_allow_html=True
)

st.markdown(
    """

""",
    unsafe_allow_html=True
)


# ==========================================
# Top Dashboard
# ==========================================

col1, col2, col3, col4 = st.columns(4)

with col1:
    st.markdown(
        """
<div class="metric-card">
<h2>665+</h2>
Knowledge Base
</div>
""",
        unsafe_allow_html=True
    )

with col2:
    st.markdown(
        """
<div class="metric-card">
<h2>MiniLM</h2>
Sentence Transformer
</div>
""",
        unsafe_allow_html=True
    )

with col3:
    st.markdown(
        """
<div class="metric-card">
<h2>Semantic</h2>
AI Search
</div>
""",
        unsafe_allow_html=True
    )

with col4:
    st.markdown(
        """
<div class="metric-card">
<h2>⚡ Fast</h2>
<1 Second
</div>
""",
        unsafe_allow_html=True
    )
# ==========================================
# Sidebar
# ==========================================

with st.sidebar:

    st.image("assets/logo.png", width=120)

    st.title("🤖 AI FAQ Chatbot")

    st.success("🟢 AI Assistant Online")

    st.markdown("---")

    st.subheader("📌 Topics")

    topics = [

        "Artificial Intelligence",
        "Machine Learning",
        "Deep Learning",
        "Computer Vision",
        "Natural Language Processing",
        "TensorFlow",
        "PyTorch",
        "CNN",
        "RNN",
        "LSTM",
        "Random Forest",
        "Decision Tree",
        "KNN",
        "Classification",
        "Clustering",
        "Data Science"

    ]

    for topic in topics:

        st.write("•", topic)

    st.markdown("---")

    st.subheader("🧠 Conversation Memory")

    memory = get_memory()

    if len(memory) == 0:

        st.info("No conversation yet.")

    else:

        for item in memory:

            st.write("**Q:**", item["question"])

            st.write("**A:**", item["answer"][:80] + "...")

            st.divider()


# ==========================================
# Suggested Questions
# ==========================================

st.markdown("## 💡 Suggested Questions")

examples = [

    "What is Artificial Intelligence?",
    "Explain Machine Learning",
    "Difference between AI and ML",
    "Explain Deep Learning",
    "Explain Neural Network",
    "Explain Computer Vision",
    "Explain NLP",
    "What is TensorFlow?",
    "Explain PyTorch",
    "What is Random Forest?",
    "Explain Decision Tree",
    "Explain CNN",
    "Explain RNN",
    "Explain LSTM",
    "Explain Precision",
    "Explain Recall",
    "Explain F1 Score",
    "Explain Classification",
    "Explain Clustering",
    "Explain Reinforcement Learning"

]

cols = st.columns(2)

for i, question in enumerate(examples):

    if cols[i % 2].button(question, use_container_width=True):

        st.session_state.input_text = question


st.markdown("---")


# ==========================================
# Chat Section
# ==========================================

st.header("💬 AI Conversation")

if "input_text" not in st.session_state:

    st.session_state.input_text = ""

user_input = st.text_input(

    "Ask anything about AI",

    value=st.session_state.input_text,

    placeholder="Type your question here..."

)

send = st.button(

    "🚀 Send",

    use_container_width=True

)
# ==========================================
# Process User Question
# ==========================================

if send:

    if user_input.strip() != "":

        with st.spinner("🤖 AI is thinking..."):

            time.sleep(0.5)

            result = get_response(user_input)

        answer = result["answer"]
        confidence = result["confidence"]
        status = result["status"]
        response_time = result["response_time"]

        related = result.get("related", [])

        st.session_state.messages.append(
            {
                "question": user_input,
                "answer": answer,
                "confidence": confidence,
                "status": status,
                "response_time": response_time,
                "related": related
            }
        )

        st.session_state.input_text = ""


# ==========================================
# Display Conversation
# ==========================================

for chat in st.session_state.messages:

    st.markdown(
        f"""
<div class="chat-user">

<b>🧑 You</b><br><br>

{chat['question']}

</div>
""",
        unsafe_allow_html=True
    )

    st.markdown(
        f"""
<div class="chat-ai">

<b>🤖 AI Assistant</b><br><br>

{chat['answer']}

</div>
""",
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "🎯 Confidence",
            f"{chat['confidence']:.2f}%"
        )

    with col2:

        st.metric(
            "🟢 Status",
            chat["status"]
        )

    with col3:

        st.metric(
            "⚡ Response Time",
            f"{chat['response_time']:.3f}s"
        )

    if len(chat["related"]) > 0:

        st.markdown("##### 🔍 Related Questions")

        for question in chat["related"]:

            st.write("•", question)

    st.markdown("---")
# ==========================================
# Bottom Buttons
# ==========================================

st.markdown("## ⚙️ Options")

col1, col2 = st.columns(2)

with col1:

    if st.button(
        "🗑 Clear Conversation",
        use_container_width=True
    ):

        st.session_state.messages = []

        st.rerun()

with col2:

    conversation = ""

    for chat in st.session_state.messages:

        conversation += f"USER:\n{chat['question']}\n\n"

        conversation += f"AI:\n{chat['answer']}\n"

        conversation += "-" * 60 + "\n\n"

    st.download_button(

        label="📄 Export Chat",

        data=conversation,

        file_name="conversation.txt",

        mime="text/plain",

        use_container_width=True

    )


# ==========================================
# Dashboard
# ==========================================

st.markdown("---")

st.header("📊 AI Dashboard")

c1, c2, c3, c4 = st.columns(4)

with c1:

    st.metric(
        "Knowledge Base",
        "665+"
    )

with c2:

    st.metric(
        "AI Model",
        "MiniLM"
    )

with c3:

    st.metric(
        "Search",
        "Semantic"
    )

with c4:

    st.metric(
        "Framework",
        "Streamlit"
    )


# ==========================================
# Features
# ==========================================

st.markdown("---")

st.header("🚀 Features")

left, right = st.columns(2)

with left:

    st.success("✅ Semantic Search")

    st.success("✅ Sentence Transformers")

    st.success("✅ Conversation Memory")

    st.success("✅ Confidence Score")

    st.success("✅ Related Questions")

with right:

    st.success("✅ Export Chat")

    st.success("✅ Response Time")

    st.success("✅ Beautiful Dashboard")

    st.success("✅ AI Knowledge Base")

    st.success("✅ Python 3.14 Compatible")


# ==========================================
# About
# ==========================================

st.markdown("---")

st.header("🤖 About This Project")

st.info(
"""

### Technologies Used

- 🧠 Sentence Transformers
- 🔍 Semantic Search
- 🤖 Natural Language Processing
- 🐍 Python
- 📚 AI Knowledge Base
- 🎨 Streamlit

The chatbot understands the meaning of questions
instead of relying only on keyword matching,
providing more intelligent responses.
"""
)


# ==========================================
# Footer
# ==========================================

st.markdown("---")

st.markdown(
"""
<div style="text-align:center; padding:20px;">

<h2>🤖 AI FAQ Chatbot Pro</h2>

<p>

Built with ❤️ using
<b>Python</b>,
<b>Sentence Transformers</b>,
<b>Semantic Search</b>,
<b>Streamlit</b>

</p>



<h4>

Developed by Abdullah Shehzad

</h4>

</div>
""",
unsafe_allow_html=True
)