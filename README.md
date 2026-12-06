# AutoTest AI

A Streamlit-based prototype for AI-assisted software testing. It uses Ollama with the `llama3.1:8b` model to:

- Generate software test cases from requirements
- Analyze code snippets for test coverage gaps
- Recommend bug fixes from error logs

## Requirements

- Python 3.9 or newer
- [Ollama](https://ollama.com/) installed and running
- The `llama3.1:8b` model downloaded in Ollama

## Setup

1. Clone this repository.
2. (Optional) Create and activate a virtual environment.
3. Install Python dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Download the model:

   ```bash
   ollama pull llama3.1:8b
   ```

5. Start the app:

   ```bash
   streamlit run Main.py
   ```

## Project files

- `Main.py` — Streamlit application and Ollama interactions
- `requirements.txt` — Python dependencies

## Notes

Ollama must be running locally before using the app. The conversation history is currently held in an in-memory Python list and resets when the app process restarts.
