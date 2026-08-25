import streamlit as st

from support_logic import analyze_customer_message


# Page configuration
st.set_page_config(
    page_title="SupportSense",
    page_icon="💬",
    layout="centered"
)


# Title
st.title("💬 SupportSense")

st.subheader("AI-Powered Customer Intent & Response Assistant")

st.write(
    "Enter a customer message and let SupportSense analyze "
    "the intent, sentiment, recommended action, and response."
)


# Customer input
message = st.text_area(
    "Customer Message",
    placeholder="Example: My order is five days late and I am really frustrated.",
    height=150
)


# Analyze button
if st.button("🔍 Analyze Message", type="primary"):

    if not message.strip():
        st.warning("Please enter a customer message.")

    else:
        with st.spinner("Analyzing customer message..."):

            try:
                result = analyze_customer_message(message)

                st.success("Analysis complete!")

                # Results
                col1, col2 = st.columns(2)

                with col1:
                    st.metric("Intent", result.intent)

                with col2:
                    st.metric("Sentiment", result.sentiment)

                st.markdown("### ⚡ Recommended Action")
                st.info(result.recommended_action)

                st.markdown("### 💬 Suggested Response")
                st.write(result.response)

            except Exception as e:
                st.error(f"Something went wrong: {e}")