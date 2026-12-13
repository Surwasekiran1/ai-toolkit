# ai-toolkit — Version 2

Prompt workshop with JSON variables and token estimates; optional Ollama and Groq playground. Ollama requires a local server; Groq requires your key and sends prompts externally.

## Run locally

Python 3.10+.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Tests

Run `python -m unittest -v`.

## Deployment

Use Streamlit Community Cloud, select this repository, main branch and app.py. Free hosting is subject to limits. Do not upload confidential data or commit API keys.

## Contributing

Open issues with synthetic reproducible examples and submit tests with changes.
