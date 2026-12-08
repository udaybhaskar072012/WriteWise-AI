
import streamlit as st
import re

# ----------------------------------
# PAGE CONFIGURATION
# ----------------------------------

st.set_page_config(
    page_title="WriteWise AI",
    page_icon="✍️",
    layout="centered"
)

# ----------------------------------
# WRITING FUNCTIONS
# ----------------------------------

def correct_grammar(text):
    corrected = text

    corrections = [
        (r"\bYesterday I goes\b", "Yesterday I went"),
        (r"\bI goes\b", "I go"),
        (r"\bI am go\b", "I am going"),
        (r"\bHe go\b", "He goes"),
        (r"\bShe go\b", "She goes"),
        (r"\bThey is\b", "They are"),
        (r"\bWe is\b", "We are"),
        (r"\bYou is\b", "You are"),
        (r"\bI has\b", "I have"),
        (r"\bHe have\b", "He has"),
        (r"\bShe have\b", "She has"),
        (r"\bdont\b", "don't"),
        (r"\bdoesnt\b", "doesn't"),
        (r"\bcant\b", "can't"),
        (r"\bwont\b", "won't"),
    ]

    for pattern, replacement in corrections:
        corrected = re.sub(
            pattern,
            replacement,
            corrected,
            flags=re.IGNORECASE
        )

    corrected = re.sub(r"\s+", " ", corrected).strip()

    if corrected and corrected[-1] not in ".!?":
        corrected += "."

    return corrected


def analyse_writing(text):
    words = re.findall(r"\b[\w']+\b", text)
    sentences = re.split(r"[.!?]+", text)

    sentences = [
        sentence for sentence in sentences
        if sentence.strip()
    ]

    word_count = len(words)
    sentence_count = len(sentences)

    average_length = (
        round(word_count / sentence_count, 1)
        if sentence_count > 0 else 0
    )

    return word_count, sentence_count, average_length


# ----------------------------------
# MAIN APPLICATION
# ----------------------------------

st.title("✍️ WriteWise AI")

st.subheader("Your Personal Writing Assistant")

st.write(
    "Improve your writing with grammar corrections "
    "and simple writing analysis."
)

st.divider()

# ----------------------------------
# TEXT INPUT
# ----------------------------------

user_text = st.text_area(
    "Enter your writing here:",
    placeholder="Start typing or paste your paragraph...",
    height=200,
    max_chars=5000
)

# ----------------------------------
# BUTTON AND RESULTS
# ----------------------------------

if st.button("✨ Improve My Writing", use_container_width=True):

    if not user_text.strip():
        st.warning("Please enter some text first.")

    else:
        corrected_text = correct_grammar(user_text)

        word_count, sentence_count, average_length = (
            analyse_writing(corrected_text)
        )

        st.success("Your writing has been analysed!")

        st.subheader("📝 Improved Writing")

        st.text_area(
            "Your corrected text:",
            value=corrected_text,
            height=180
        )

        st.download_button(
            label="📥 Download Corrected Writing",
            data=corrected_text,
            file_name="writewise_corrected.txt",
            mime="text/plain",
            use_container_width=True
        )

        st.divider()

        st.subheader("📊 Writing Statistics")

        col1, col2, col3 = st.columns(3)

        col1.metric("Words", word_count)
        col2.metric("Sentences", sentence_count)
        col3.metric("Avg. words/sentence", average_length)

        st.info(
            "These corrections use basic Python rules. "
            "More advanced AI-powered features will be added "
            "in a future version."
        )

# ----------------------------------
# FOOTER
# ----------------------------------

st.divider()

st.caption("WriteWise AI | Version 2.0")

st.caption("Made with Python and Streamlit")

