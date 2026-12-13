"""Streamlit front end for the AI Toolkit."""
import json
from pathlib import Path
from urllib.error import HTTPError, URLError

import streamlit as st

from advanced import chat
from toolkit import estimate, render

st.set_page_config(page_title="AI Toolkit | Developer Studio", page_icon="✦", layout="wide")
styles = Path(__file__).with_name("studio.css").read_text(encoding="utf-8")
st.markdown(f"<style>{styles}</style>", unsafe_allow_html=True)
st.markdown(
    """
    <header class="studio-hero" aria-labelledby="studio-title">
      <p class="studio-kicker">✦ DEVELOPER TOOLS / AI</p>
      <h1 id="studio-title">AI Developer Studio</h1>
      <p>Build a repeatable prompt, preview the exact text, then test it with a model when you're ready.</p>
      <div class="studio-tags"><span>No key needed for the workshop</span><span>Plain-text export</span></div>
    </header>
    """,
    unsafe_allow_html=True,
)

EXAMPLES = {
    "Explain a topic": ("Explain {topic} simply for a {audience}.", {"topic": "Python", "audience": "beginner"}),
    "Plan a project": ("Create a {days}-day plan to {goal}. Include a daily deliverable.", {"days": 5, "goal": "build a portfolio"}),
    "Review a draft": ("Review this draft for {priority}. Suggest three specific improvements.\n\n{draft}", {"priority": "clarity", "draft": "Write a useful daily summary."}),
}


def load_example(name):
    template, variables = EXAMPLES[name]
    st.session_state["template"] = template
    st.session_state["variables"] = json.dumps(variables, ensure_ascii=False, indent=2)


def friendly_error(exc, provider):
    if isinstance(exc, HTTPError):
        if exc.code in (401, 403):
            return "The provider rejected access. Check the API key and model permissions."
        if exc.code == 404:
            return "The provider could not find that model. Check the model ID."
        if exc.code == 429:
            return "The provider is rate-limiting requests. Check your quota or try again later."
        return f"The provider returned HTTP {exc.code}. Try again later."
    if isinstance(exc, TimeoutError):
        return "The request timed out. Check whether the provider is running and try again."
    if isinstance(exc, URLError):
        if provider == "ollama":
            return "Could not reach Ollama. Run Ollama and Streamlit on the same local computer, or use Groq for the hosted demo."
        return "Could not reach Groq. Check connectivity and try again."
    return "The provider did not return a readable response."


workshop, playground = st.tabs(["Prompt workshop", "Model playground"])
with workshop:
    st.caption("WORKSPACE 01 · NO API KEY")
    st.subheader("Compose a prompt you can reuse")
    st.write("Start from an example or write your own. Replace placeholders like {topic} using a JSON object.")
    example_cols = st.columns(3)
    for col, name in zip(example_cols, EXAMPLES):
        with col:
            st.button(name, on_click=load_example, args=(name,))

    editor, preview = st.columns([1, 1], gap="large")
    with editor:
        with st.container(border=True):
            st.markdown("#### 01 · Write")
            template = st.text_area("Template", "Explain {topic} simply.", height=135, key="template")
            values = st.text_area("Variables (JSON)", '{"topic":"Python"}', height=130, key="variables")
    with preview:
        with st.container(border=True):
            st.markdown("#### 02 · Preview & export")
            try:
                variables = json.loads(values)
                if not isinstance(variables, dict):
                    raise TypeError("Variables must be a JSON object.")
                prompt = render(template, variables)
            except json.JSONDecodeError:
                st.warning('Variables must be valid JSON, for example: {"topic": "Python"}.')
            except KeyError as exc:
                st.warning(f"Add a value for {exc.args[0]!r} to the JSON object.")
            except (TypeError, ValueError, AttributeError, IndexError):
                st.warning("Check your template and variables. Use named placeholders and a JSON object.")
            else:
                st.code(prompt, language=None)
                st.metric("Approximate tokens", estimate(prompt))
                st.caption("Character-based estimate, not a model tokenizer.")
                st.download_button("Download prompt", prompt, "prompt.txt", mime="text/plain")

with playground:
    st.caption("WORKSPACE 02 · OPTIONAL MODEL ACCESS")
    st.subheader("Run a single model call")
    st.write("Pick a provider and supply a model ID. Your prompt only goes to a provider when you select Generate.")
    setup, conversation = st.columns([1, 1], gap="large")
    with setup:
        with st.container(border=True):
            st.markdown("#### 01 · Configure")
            provider = st.selectbox(
                "Provider", ["ollama", "groq"],
                format_func=lambda value: {"ollama": "Ollama · local only", "groq": "Groq · API key required"}[value],
            )
            if provider == "ollama":
                st.info("Ollama must run on the same computer as Streamlit. The public demo cannot use Ollama on your PC.")
            else:
                st.info("Groq works with your API key. It receives the prompt and applies your account's quota. Don't send confidential data.")
            model = st.text_input("Model ID", placeholder="Enter an installed or available model ID")
            key = st.text_input("Groq API key", type="password") if provider == "groq" else ""
    with conversation:
        with st.container(border=True):
            st.markdown("#### 02 · Send & read")
            message = st.text_area("Message", placeholder="What should the model answer?", height=140)
            ready = bool(model.strip() and message.strip() and (provider == "ollama" or key.strip()))
            st.caption("Enter a model ID and a message." if provider == "ollama" else "Enter a model ID, a message, and your Groq API key.")
            if st.button("Generate", type="primary", disabled=not ready):
                with st.spinner("Waiting for the provider…"):
                    try:
                        response = chat(message, model.strip(), provider, key.strip())
                    except (OSError, ValueError, TypeError, KeyError, IndexError) as exc:
                        st.error(friendly_error(exc, provider))
                    else:
                        st.markdown("##### Model response")
                        st.text(response)
st.divider()
st.caption("AI Toolkit · Open source developer utilities")
