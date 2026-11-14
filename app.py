import streamlit as st
from spam_model import predict_message
st.set_page_config(
    page_title="SpamGuard AI",
    page_icon="🛡️",
    layout="centered"
)

st.title("🛡️ SpamGuard AI")
st.subheader("Intelligent Message Detection")

st.write(
    "Enter a message below to check whether "
    "it is spam or legitimate."
)

message = st.text_area(
    "Your message",
    placeholder="Paste your message here...",
    height=150
)
if st.button("Analyze Message"):

    if message.strip():

        result, probability = predict_message(message)

        if result == "spam":
            st.error("⚠️ This message is SPAM!")

        else:
            st.success("✅ This message is HAM (Legitimate).")

        st.write(
            f"Spam Probability: {probability * 100:.2f}%"
        )

    else:
        st.warning("Please enter a message first.")