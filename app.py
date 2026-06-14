import streamlit as st
from PyPDF2 import PdfReader
from transformers import pipeline
import textwrap

# Load model once
@st.cache_resource
def load_model():
    return pipeline("text-generation", model="google/flan-t5-small")

generator = load_model()

st.title("📚 AI Study Notes Generator (Large PDF Support)")

uploaded_file = st.file_uploader("Upload Study PDF", type="pdf")


# -------- Function to extract text --------
def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ""

    for page in reader.pages:
        text += page.extract_text() + "\n"

    return text


# -------- Chunking Function --------
def chunk_text(text, chunk_size=1000):
    return textwrap.wrap(text, chunk_size)


# -------- Summarize Large Text --------
def summarize_large_text(text, prompt_prefix):

    chunks = chunk_text(text)

    summaries = []

    progress = st.progress(0)

    for i, chunk in enumerate(chunks):

        prompt = f"{prompt_prefix}\n{chunk}"

        result = generator(prompt, max_length=150, do_sample=False)

        summaries.append(result[0]["generated_text"])

        progress.progress((i + 1) / len(chunks))

    combined_summary = " ".join(summaries)

    # Final refinement summary
    final_prompt = f"Create a final refined version:\n{combined_summary}"

    final_result = generator(final_prompt, max_length=200, do_sample=False)

    return final_result[0]["generated_text"]


if uploaded_file is not None:

    text = extract_text_from_pdf(uploaded_file)

    st.subheader("📄 Extracted Text Preview")

    st.write(text[:1500])


    # -------- SUMMARY --------
    if st.button("Generate Full Summary"):

        final_summary = summarize_large_text(text, "Summarize this text:")

        st.subheader("📝 Summary")

        st.write(final_summary)


    # -------- KEY POINTS --------
    if st.button("Generate Key Points"):

        key_points = summarize_large_text(text, "List key points:")

        st.subheader("⭐ Key Points")

        st.write(key_points)


    # -------- EXAM QUESTIONS --------
    if st.button("Generate Exam Questions"):

        questions = summarize_large_text(text, "Generate important exam questions:")

        st.subheader("❓ Important Questions")

        st.write(questions)


    # -------- SIMPLE EXPLANATION --------
    if st.button("Explain in Simple Language"):

        simple = summarize_large_text(text, "Explain this in simple language:")

        st.subheader("📘 Simplified Explanation")

        st.write(simple)