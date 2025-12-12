import streamlit as st
import os
import socket
import time

# Local imports
import config
from llm_setup import get_llm
from chains import (
    get_study_plan_chain,
    get_explanation_chain,
    get_practice_questions_chain,
    get_comprehensive_chain
)


# ===============================================================
# DOCKER CHECK FUNCTION
# ===============================================================
def get_docker_info():
    """Retrieve Docker container details (safe for local too)."""
    try:
        hostname = socket.gethostname()
        return {
            "container_id": hostname,
            "is_docker": os.path.exists("/.dockerenv"),
            "hostname": hostname,
        }
    except:
        return {"is_docker": False}


# ===============================================================
# STREAMLIT PAGE CONFIGURATION
# ===============================================================
st.set_page_config(
    page_title="Study Copilot 🚀",
    page_icon="📚",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom CSS
st.markdown(
    """
<style>
.main-title {
    font-size: 3rem !important;
    color: #4F46E5 !important;
    text-align: center;
    font-weight: 800;
}
.subtitle {
    text-align: center;
    color: #6B7280;
    margin-bottom: 2rem;
    font-size: 1.2rem;
}
.response-box {
    background-color: white;
    border: 1px solid #E5E7EB;
    border-radius: 8px;
    padding: 1.5rem;
    margin: 1rem 0;
    box-shadow: 0 1px 3px rgba(0,0,0,0.1);
}
</style>
""",
    unsafe_allow_html=True,
)


# ===============================================================
# SIDEBAR CONTENT
# ===============================================================
with st.sidebar:
    st.title("⚙️ Configuration")

    # Docker Information
    docker_info = get_docker_info()
    if docker_info["is_docker"]:
        st.success("🐳 Running in Docker")
        with st.expander("Docker Container Info"):
            st.write(f"Container ID: {docker_info['hostname']}")

    # API status
    if config.GROQ_API_KEY:
        st.success("✅ Groq API Connected")
    else:
        st.error("❌ Missing Groq API Key")

    # Model selector
    model_options = list(config.GROQ_MODELS.keys())
    selected_model = st.selectbox(
        "Select AI Model",
        model_options,
        index=model_options.index(config.DEFAULT_MODEL),
    )

    # Parameters
    temperature = st.slider(
        "Temperature", 0.0, 1.0, config.DEFAULT_TEMPERATURE, 0.1
    )

    max_tokens = st.slider(
        "Max Tokens", 256, 4096, config.DEFAULT_MAX_TOKENS, 256
    )


# ===============================================================
# MAIN PAGE
# ===============================================================
st.markdown('<h1 class="main-title">🚀 Study Copilot</h1>', unsafe_allow_html=True)
st.markdown(
    '<p class="subtitle">Your personal AI-powered study assistant.</p>',
    unsafe_allow_html=True,
)


# ===============================================================
# TABS
# ===============================================================
tab1, tab2, tab3, tab4 = st.tabs(
    ["📚 Study Planner", "🎓 Concept Explainer", "❓ Q&A Practice", "📊 Progress Dashboard"]
)


# ===============================================================
# TAB 1: STUDY PLANNER
# ===============================================================
with tab1:
    st.header("📚 Create Your Study Plan")

    track = st.selectbox(
        "Learning Track:",
        ["Software Engineering", "Data Science", "Web Development"],
    )

    duration = st.selectbox(
        "Study Duration:", ["1 week", "2 weeks", "1 month"]
    )

    hours_per_day = st.slider("Hours per day:", 1, 8, 3)

    experience_level = st.select_slider(
        "Your Experience Level:",
        ["Beginner", "Intermediate", "Advanced"],
    )

    topics = st.text_area("Topics to Cover:", height=150)

    if st.button("🚀 Generate Study Plan"):
        if not topics.strip():
            st.error("❌ Please enter topics!")
        else:
            with st.spinner("Generating study plan..."):
                try:
                    start_time = time.time()

                    plan_chain = get_study_plan_chain(
                        model_id=selected_model, temperature=temperature
                    )

                    plan_result = plan_chain.run(
                        {
                            "topics": topics,
                            "duration": duration,
                            "track": track,
                            "experience_level": experience_level,
                            "hours_per_day": hours_per_day,
                        }
                    )

                    end_time = time.time()
                    st.markdown("### ✅ Your Study Plan")
                    st.markdown(
                        f"<div class='response-box'>{plan_result}</div>",
                        unsafe_allow_html=True,
                    )
                    st.success(f"Generated in {round(end_time - start_time, 2)}s")
                except Exception as e:
                    st.error(f"❌ Error: {e}")


# ===============================================================
# TAB 2: CONCEPT EXPLAINER
# ===============================================================
with tab2:
    st.header("🎓 Concept Explainer")

    concept = st.text_input("Enter a topic to explain:")

    if st.button("Explain Concept"):
        if concept.strip():
            with st.spinner("Explaining concept..."):
                try:
                    chain = get_explanation_chain(
                        model_id=selected_model, temperature=temperature
                    )
                    result = chain.run({"concept": concept})
                    st.markdown(
                        f"<div class='response-box'>{result}</div>",
                        unsafe_allow_html=True,
                    )
                except Exception as e:
                    st.error(f"❌ Error: {e}")
        else:
            st.warning("Enter a concept to explain.")


# ===============================================================
# TAB 3: Q&A PRACTICE
# ===============================================================
with tab3:
    st.header("❓ Q&A Practice")

    topic = st.text_input("Topic for questions:")

    if st.button("Generate Questions"):
        if topic.strip():
            with st.spinner("Creating questions..."):
                try:
                    chain = get_practice_questions_chain(
                        model_id=selected_model, temperature=temperature
                    )
                    result = chain.run({"topic": topic})
                    st.markdown(
                        f"<div class='response-box'>{result}</div>",
                        unsafe_allow_html=True,
                    )
                except Exception as e:
                    st.error(f"❌ Error: {e}")
        else:
            st.warning("Enter a topic.")


# ===============================================================
# TAB 4: PROGRESS DASHBOARD
# ===============================================================
with tab4:
    st.header("📊 Progress Dashboard")
    st.info("Progress dashboard coming soon! 🚧")
