
import streamlit as st
import re

st.set_page_config(
    page_title="WriteWise AI",
        page_icon="✍️"
        )

        st.title("✍️ WriteWise AI")
        st.caption("Your personal English writing assistant")

        def correct_grammar(text):
            rules = [
                    (r"\bYesterday I goes\b", "Yesterday I went"),
                            (r"\bI goes\b", "I go"),
                                    (r"\bhe go\b", "he goes"),
                                            (r"\bshe go\b", "she goes"),
                                                    (r"\bwe was\b", "we were"),
                                                            (r"\bthey was\b", "they were"),
                                                                    (r"\bI has\b", "I have"),
                                                                            (r"\bhe have\b", "he has"),
                                                                                ]

                                                                                    for pattern, replacement in rules:
                                                                                            text = re.sub(
                                                                                                        pattern,
                                                                                                                    replacement,
                                                                                                                                text,
                                                                                                                                            flags=re.IGNORECASE
                                                                                                                                                    )

                                                                                                                                                        return re.sub(r"\s+([,.!?])", r"\1", text).strip()


                                                                                                                                                        def analyse_writing(text):
                                                                                                                                                            words = re.findall(r"\b[\w']+\b", text)
                                                                                                                                                                sentences = re.split(r'[.!?]+', text)

                                                                                                                                                                    sentence_count = len([
                                                                                                                                                                            s for s in sentences if s.strip()
                                                                                                                                                                                ])

                                                                                                                                                                                    return {
                                                                                                                                                                                            "Word count": len(words),
                                                                                                                                                                                                    "Sentence count": sentence_count
                                                                                                                                                                                                        }


                                                                                                                                                                                                        user_text = st.text_area(
                                                                                                                                                                                                            "Enter your writing:",
                                                                                                                                                                                                                height=200
                                                                                                                                                                                                                )

                                                                                                                                                                                                                if st.button("Correct My Writing"):

                                                                                                                                                                                                                    if not user_text.strip():
                                                                                                                                                                                                                            st.warning("Please enter some text.")

                                                                                                                                                                                                                                elif len(user_text) > 5000:
                                                                                                                                                                                                                                        st.warning("Maximum 5,000 characters allowed.")

                                                                                                                                                                                                                                            else:
                                                                                                                                                                                                                                                    corrected = correct_grammar(user_text)

                                                                                                                                                                                                                                                            st.subheader("Corrected Writing")
                                                                                                                                                                                                                                                                    st.success(corrected)

                                                                                                                                                                                                                                                                            st.subheader("Writing Statistics")

                                                                                                                                                                                                                                                                                    statistics = analyse_writing(user_text)

                                                                                                                                                                                                                                                                                            col1, col2 = st.columns(2)

                                                                                                                                                                                                                                                                                                    col1.metric(
                                                                                                                                                                                                                                                                                                                "Words",
                                                                                                                                                                                                                                                                                                                            statistics["Word count"]
                                                                                                                                                                                                                                                                                                                                    )

                                                                                                                                                                                                                                                                                                                                            col2.metric(
                                                                                                                                                                                                                                                                                                                                                        "Sentences",
                                                                                                                                                                                                                                                                                                                                                                    statistics["Sentence count"]
                                                                                                                                                                                                                                                                                                                                                                            )

                                                                                                                                                                                                                                                                                                                                                                                    st.download_button(
                                                                                                                                                                                                                                                                                                                                                                                                "Download Corrected Text",
                                                                                                                                                                                                                                                                                                                                                                                                            corrected,
                                                                                                                                                                                                                                                                                                                                                                                                                        file_name="corrected_writing.txt"
                                                                                                                                                                                                                                                                                                                                                                                                                                )

                                                                                                                                                                                                                                                                                                                                                                                                                                st.divider()
                                                                                                                                                                                                                                                                                                                                                                                                                                st.caption("WriteWise AI | Development Version")
