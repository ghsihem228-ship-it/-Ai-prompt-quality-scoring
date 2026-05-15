import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
st.markdown("""
<style>

.main {
    background-color: #0E1117;
    color: white;
}

h1, h2, h3 {
    color: #00FFAA;
}

.stButton>button {
    background-color: #00FFAA;
    color: black;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

.stTextArea textarea {
    border-radius: 10px;
    border: 2px solid #00FFAA;
}

[data-testid="stSidebar"] {
    background-color: #111827;
}

</style>
""", unsafe_allow_html=True)
from prompt_scorer import score_prompt, generate_suggestions
st.set_page_config(
    page_title="AI Prompt Quality Scoring",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Prompt Quality Scoring System")

st.write("""
This app evaluates AI prompts based on clarity, context,
structure, output format, and usefulness.
""")

page = st.sidebar.radio(
    "Navigation",
    ["Single Prompt Scoring", "Dataset Analysis"]
)

if page == "Single Prompt Scoring":
    st.header("🔍 Single Prompt Scoring")

    prompt = st.text_area(
        "Enter your AI prompt:",
        height=150,
        placeholder="Explain machine learning with examples for a beginner student in bullet points."
    )

    if st.button("🚀 Evaluate Prompt"):
        if prompt.strip() == "":
            st.warning("Please enter a prompt first.")
        else:
            score, quality, feedback = score_prompt(prompt)

            st.subheader("📊 Evaluation Result")
            st.metric("Prompt Score", f"{score}/100")
            st.progress(score / 100)

            if quality == "Excellent":
                st.success(f"Quality: {quality}")
            elif quality == "Good":
                st.info(f"Quality: {quality}")
            elif quality == "Average":
                st.warning(f"Quality: {quality}")
            else:
                st.error(f"Quality: {quality}")

            st.subheader("🧠 Feedback")
            if feedback:
                for item in feedback:
                    st.write(f"- {item}")
            else:
                st.write("✅ Excellent prompt. It is clear, detailed, and useful.")

elif page == "Dataset Analysis":
    st.header("📊 Dataset Prompt Analysis")

    uploaded_file = st.file_uploader("Upload a CSV file", type=["csv"])

    if uploaded_file is not None:
        df = pd.read_csv(uploaded_file)
    else:
        df = pd.read_csv("sample_prompts.csv")

    st.subheader("Dataset Preview")
    st.dataframe(df)

    scores = []
    qualities = []

    for prompt in df["prompt"]:
        score, quality, feedback = score_prompt(prompt)
        scores.append(score)
        qualities.append(quality)

    df["score"] = scores
    df["quality"] = qualities

    st.subheader("Scored Dataset")
    st.dataframe(df)

    st.metric("Average Score", round(df["score"].mean(), 2))

    st.subheader("📈 Score Distribution")

    fig, ax = plt.subplots(figsize=(8, 4))
    ax.bar(df["prompt"], df["score"])
    plt.xticks(rotation=15)
    ax.set_ylabel("Score")
    ax.set_xlabel("Prompt")
    ax.set_title("Prompt Scores")
    st.pyplot(fig)

    st.subheader("Quality Distribution")

    quality_counts = df["quality"].value_counts()

    fig, ax = plt.subplots()
    ax.bar(quality_counts.index, quality_counts.values)
    ax.set_xlabel("Quality")
    ax.set_ylabel("Number of Prompts")
    ax.set_title("Prompt Quality Distribution")
    st.pyplot(fig)

    csv = df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download Results CSV",
        data=csv,
        file_name="scored_prompts.csv",
        mime="text/csv"
    )

st.caption("Built by Sihem Gherissi | AI Training Specialist | Data Analyst")