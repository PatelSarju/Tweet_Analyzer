import streamlit as st
from llm_utils import call_gemini, TEMPLATES

# Initialize editable app name in session state
if "app_name" not in st.session_state:
    st.session_state.app_name = "Tweet Sentiment Analyzer"

st.title(st.session_state.app_name)

with st.expander("Edit App Name"):
    new_app_name = st.text_input("App Name", value=st.session_state.app_name)
    if st.button("Save App Name"):
        if new_app_name.strip():
            st.session_state.app_name = new_app_name.strip()
            st.rerun()

# Let user choose a template or write their own
template_options = list(TEMPLATES.keys()) + ["Custom (Write your own)"]
template_name = st.selectbox("Choose Template", template_options)

if template_name == "Custom (Write your own)":
    default_template = ""
    placeholder_text = "Write your custom system instruction here..."
else:
    default_template = TEMPLATES[template_name]
    placeholder_text = ""

custom_template = st.text_area(
    "System Instruction (Your Template)",
    value=default_template,
    placeholder=placeholder_text,
    height=130,
)

user_prompt = st.text_area("Enter your prompt:")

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




