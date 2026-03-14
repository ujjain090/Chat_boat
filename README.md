# Chat with Gemini LLM

A simple chatbot built with Streamlit and LangChain that streams responses from Google's Gemini model.

## Setup

1. Get a Google API key from [Google AI Studio](https://aistudio.google.com/apikey)

2. Create a `.env` file in the project root:

```
GOOGLE_API_KEY=your_api_key_here
```

3. Install dependencies and run:

```bash
uv sync
streamlit run app.py
```

Opens at `http://localhost:8501`

## Tech Stack

- Streamlit — chat UI
- LangChain — model interface
- Gemini 2.5 Flash — LLM
