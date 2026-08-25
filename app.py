import streamlit as st

from support_logic import (
    analyze_customer_message,
    rule_based_analyze,
)


# --------------------------------------------------
# Page Configuration
# --------------------------------------------------

st.set_page_config(
    page_title="SupportSense",
    page_icon="💬",
    layout="centered",
)


# --------------------------------------------------
# Header
# --------------------------------------------------

st.title("💬 SupportSense")

st.subheader(
    "AI-Powered Customer Intent & Response Assistant"
)

st.write(
    "Enter a customer message and let SupportSense analyze "
    "the intent, sentiment, recommended action, and response."
)


# --------------------------------------------------
# Customer Input
# --------------------------------------------------

message = st.text_area(
    "Customer Message",
    placeholder=(
        "Example: My order is five days late "
        "and I am really frustrated."
    ),
    height=150,
)


# --------------------------------------------------
# Analyze Button
# --------------------------------------------------

if st.button("🔍 Analyze Message", type="primary"):

    if not message.strip():

        st.warning("Please enter a customer message.")

    else:

        with st.spinner("Analyzing customer message..."):

            try:
                # AI analysis
                result = analyze_customer_message(message)

                # Rule-based analysis
                rule_result = rule_based_analyze(message)

                st.success("Analysis complete!")

                # --------------------------------------------------
                # AI Analysis Results
                # --------------------------------------------------

                st.markdown("## 🤖 AI Analysis")

                col1, col2 = st.columns(2)

                with col1:
                    st.metric(
                        "Intent",
                        result.intent,
                    )

                with col2:
                    st.metric(
                        "Sentiment",
                        result.sentiment,
                    )

                st.markdown(
                    "### ⚡ Recommended Action"
                )

                st.info(
                    result.recommended_action
                )

                st.markdown(
                    "### 💬 Suggested Response"
                )

                st.write(result.response)

                # --------------------------------------------------
                # AI vs Rule-Based Comparison
                # --------------------------------------------------

                st.markdown("---")

                st.markdown(
                    "## 🤖 AI vs Rule-Based Automation"
                )

                st.write(
                    "This comparison demonstrates the difference "
                    "between a fixed rule-based system and an AI "
                    "system that interprets the overall message."
                )

                col1, col2 = st.columns(2)

                # Rule-Based System
                with col1:

                    st.markdown(
                        "### 🔧 Rule-Based System"
                    )

                    st.write(
                        f"**Intent:** "
                        f"{rule_result['intent']}"
                    )

                    st.write(
                        f"**Action:** "
                        f"{rule_result['recommended_action']}"
                    )

                    st.caption(
                        "Uses fixed keyword-based rules."
                    )

                # AI System
                with col2:

                    st.markdown(
                        "### 🧠 AI System"
                    )

                    st.write(
                        f"**Intent:** "
                        f"{result.intent}"
                    )

                    st.write(
                        f"**Action:** "
                        f"{result.recommended_action}"
                    )

                    st.caption(
                        "Uses AI to interpret the customer message."
                    )

                # --------------------------------------------------
                # Responsible AI
                # --------------------------------------------------

                st.markdown("---")

                st.markdown(
                    "## 🛡️ Responsible AI"
                )

                st.warning(
                    "AI-generated responses may contain incorrect "
                    "information. Human review is recommended for "
                    "important decisions."
                )

                st.caption(
                    "Do not enter sensitive personal information."
                )

            except Exception as e:

                st.error(
                    f"Something went wrong: {e}"
                )