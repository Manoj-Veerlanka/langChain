# LangChain course

This example runs a LangChain summarization prompt through Ollama.

## Ollama Cloud

Create an [Ollama API key](https://ollama.com/settings/keys) and add these settings to `.env` in the project directory.

```dotenv
OLLAMA_API_KEY=your_key_here
OLLAMA_MODEL=gemma4:31b
```

Run `uv run main.py`. When `OLLAMA_API_KEY` is set, the script sends the prompt to Ollama Cloud. A local Ollama installation is optional for cloud use.

## Local Ollama

Leave `OLLAMA_API_KEY` unset for local use. Install and launch [Ollama for Windows](https://ollama.com/download/windows), then run these commands in PowerShell from the project directory.

```powershell
ollama pull qwen2.5:1.5b
uv run main.py
```

To use another model you have pulled, set `OLLAMA_MODEL` in your `.env` file or PowerShell session.
