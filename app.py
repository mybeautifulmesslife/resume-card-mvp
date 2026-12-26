import streamlit as st
from resume_card import make_resume_card, gemini_ai
from storage import save_card, load_latest_card

st.set_page_config(
    page_title="Resume Card",
    page_icon="🧭"
)

st.title("🧭 Resume Card")
st.caption("AI-powered interruption recovery")

notes = st.text_area(
    "What were you doing before you got interrupted?",
    placeholder="Enter anything you remember...",
    height=150
)

st.caption("Avoid including sensitive personal information.")

if "card" not in st.session_state:
    st.session_state.card = ""

if st.button("Generate Resume Card"):
    if not notes.strip():
        st.warning("Jot down anything you remember.")
    else:
        with st.spinner("Creating your Resume Card..."):
            try:
                st.session_state.card = make_resume_card(
                    notes, gemini_ai
                )
            except Exception:
                st.error("Unable to generate a card. Please try again.")

if st.button("Load Latest Card"):
    latest = load_latest_card()

    if latest:
        st.session_state.card = latest
    else:
        st.info("No saved cards yet.")

if st.session_state.card:
    st.subheader("Your Resume Card")

    st.text_area(
        "Review and edit your card",
        key="card",
        height=300
    )

    if st.button("Save Resume Card"):
        if st.session_state.card.strip():
            save_card(st.session_state.card)
            st.success("Resume Card saved!")
        else:
            st.warning("Your card is empty.")