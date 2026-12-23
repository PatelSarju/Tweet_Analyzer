import streamlit as st
from llm_utils import call_gemini, TEMPLATES

st.title("Tweet Sentiment Analyzer")

# Let user choose a template or write their own
template_name = st.selectbox("Choose Template", list(TEMPLATES.keys()))
custom_template = st.text_area(
    "System Instruction (Your Template)",
    value=TEMPLATES[template_name],
    height=130,
)

user_prompt = st.text_area("Enter your tweet:")

if st.button("Run Gemini"):
    if user_prompt.strip():
        result = call_gemini(
            prompt=user_prompt,
            system_instruction=custom_template,  # Sends the selected/edited template
            temperature=0.3,
        )
        if result["error"]:
            st.error(result["error"])
        else:
            st.write(result["text"])
            st.caption(
                f"Tokens: {result['total_tokens']} | Latency: {result['latency_sec']}s"
            )
            
