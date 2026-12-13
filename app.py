import streamlit as st
import json
from toolkit import estimate,render
from advanced import chat
st.set_page_config(page_title="AI Toolkit",layout="wide")
st.title("AI Developer Studio")
tab,assistant=st.tabs(["Prompt workshop","Model playground"])
with tab:
    template=st.text_area("Template","Explain {topic} simply.")
    values=st.text_area("Variables (JSON)",'{"topic":"Python"}')
    try:
        prompt=render(template,json.loads(values))
        st.code(prompt,language=None)
        st.metric("Approximate tokens",estimate(prompt))
        st.download_button("Save prompt",prompt,"prompt.txt")
    except Exception as e: st.warning(str(e))
with assistant:
    provider=st.selectbox("Provider",["ollama","groq"])
    model=st.text_input("Installed or available model ID")
    key=st.text_input("Groq API key",type="password") if provider=="groq" else ""
    prompt=st.text_area("Message")
    st.caption("Ollama requires a local server; Groq sends your prompt to an external API. Check quotas and privacy.")
    if st.button("Generate",disabled=not(model and prompt and (provider=="ollama" or key))):
        try: st.write(chat(prompt,model,provider,key))
        except Exception as e: st.error(str(e))
