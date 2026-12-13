![AI Developer Studio: prompt workshop and model playground](assets/studio-banner.svg)

# AI Toolkit · Developer Studio

Design a repeatable prompt, preview it as you edit, and export it before making a model call.

**[Launch the live demo](https://ai-toolkit-ks.streamlit.app/)** · [Developer portfolio](https://surwasekiran1.github.io/developer-portfolio/) · [Changelog](CHANGELOG.md)

[![Tests](https://github.com/Surwasekiran1/ai-toolkit/actions/workflows/ci.yml/badge.svg)](https://github.com/Surwasekiran1/ai-toolkit/actions/workflows/ci.yml) [![MIT license](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

| Workspace | What you can do | What you need |
| --- | --- | --- |
| **Prompt workshop** | Try a starter template, fill JSON variables, preview text and download a `prompt.txt` file. | No API key, no model call. |
| **Ollama playground** | Send one prompt to a model running on your own machine. | Ollama and Streamlit on the same computer, plus an installed model. |
| **Groq playground** | Send a prompt to a hosted model. | Your own Groq API key and an available model ID. Observe quotas and avoid confidential data. |

The public demo cannot reach Ollama on your PC. For a no-key test, open **Prompt workshop** and select **Explain a topic**.

## Run locally

Python 3.10+.

```sh
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

## Tests

Run `python -m unittest -v`.

## Deployment

On Streamlit Community Cloud, select this repository, the `main` branch, and `app.py`. The hosted workshop needs no key; Groq requires a key entered in the app. Free hosting is subject to limits. Do not upload confidential data or commit API keys.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md).

## Explore the projects

- [data-annotation-toolkit demo](https://data-annotation-toolkit-ks.streamlit.app/) · [Source](https://github.com/Surwasekiran1/data-annotation-toolkit)
- [ai-toolkit demo](https://ai-toolkit-ks.streamlit.app/) · [Source](https://github.com/Surwasekiran1/ai-toolkit)
- [excel-automation-toolkit demo](https://excel-automation-toolkit-ks.streamlit.app/) · [Source](https://github.com/Surwasekiran1/excel-automation-toolkit)
- [developer-portfolio demo](https://surwasekiran1.github.io/developer-portfolio/) · [Source](https://github.com/Surwasekiran1/developer-portfolio)

## Project maintenance

- [MIT license](LICENSE)
- [Contribution guide](CONTRIBUTING.md)
- [Changelog](CHANGELOG.md)
- [Report a bug or request a feature](https://github.com/Surwasekiran1/ai-toolkit/issues/new/choose)

Version 2.0.0 is planned; see the changelog for current scope. No external developer programme affiliation is claimed.
