# LangChain Google Search Agent Bot

Ask a question in a Streamlit chat window, then ask a follow-up in the same conversation. The LangChain agent uses Groq’s `openai/gpt-oss-20b` model to answer and can call Serper to look up current information on Google. Chat history is held in memory for the current Streamlit session.

## What you need

- Git and Python 3.12. The app was checked locally with Python 3.12.8.
- An internet connection and two API keys. Both keys are needed at startup.

| Environment variable | What it does | Where to get it |
| --- | --- | --- |
| `GROQ_API_KEY` | Runs the chat model on Groq | [Groq Console](https://console.groq.com/keys) |
| `SERPER_API_KEY` | Lets the agent search Google through Serper | [Serper](https://serper.dev/) |

These are the only keys the script reads through its integrations. The requirements file includes additional LangChain providers used elsewhere in the learning project.

## Run locally

### 1. Clone the repository

```shell
git clone https://github.com/jimit12/langchain-google-search-agent-bot.git
cd langchain-google-search-agent-bot
```

### 2. Create a virtual environment and install dependencies

**Windows PowerShell**

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

**macOS or Linux**

```sh
python3.12 -m venv .venv
./.venv/bin/python -m pip install -r requirements.txt
```

### 3. Configure the keys

On first setup, copy `.env.example` to a file named `.env` in the repository root.

| Windows PowerShell | macOS or Linux |
| --- | --- |
| `Copy-Item .env.example .env` | `cp .env.example .env` |

Open `.env` in your editor and replace the placeholders below with your own keys. Keep this file local because it contains your credentials.

```dotenv
GROQ_API_KEY=your_groq_key_here
SERPER_API_KEY=your_serper_key_here
```

### 4. Start Streamlit

**Windows PowerShell**

```powershell
.\.venv\Scripts\python.exe -m streamlit run 3_QNA_BOT_GROQ.py
```

**macOS or Linux**

```sh
./.venv/bin/python -m streamlit run 3_QNA_BOT_GROQ.py
```

Open the **Local URL** printed in the terminal, usually `http://localhost:8501`. Try “Search for the latest stable Python release,” followed by “When was that version released?” Press **Ctrl+C** in the terminal to stop the server.

## What to expect on startup

The script sends a built-in demo question about India’s prime minister and prints the answer in the terminal before it draws the chat interface. Streamlit reruns the script when you submit a message, so the demo runs again and uses additional API requests. If the page fails before the chat box appears, check that both keys are set in `.env`, that your Groq account can use `openai/gpt-oss-20b`, and that the relevant service has quota available. Restart Streamlit after changing the keys.

## Screenshots 

<img width="964" height="815" alt="image" src="https://github.com/user-attachments/assets/2cb17e46-81a3-4577-a863-b5d98a9ce864" />
