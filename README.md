# Customer Support Chatbot

A friendly terminal-based chatbot that answers customer questions using your business FAQ and OpenRouter AI.

## How It Works

1. Reads `faq.txt` to understand your business policies
2. Connects to OpenRouter's OpenAI-compatible API for smart responses
3. Runs in a loop — you ask questions, the bot responds
4. Type `exit` or `quit` to stop

## Requirements

- Python 3.10+
- An [OpenRouter](https://openrouter.ai) account and API key

## Setup

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Add Your API Key

Copy the example environment file and add your OpenRouter API key:

```bash
cp .env.example .env
```

Then edit `.env` and replace `your-api-key-here` with your actual key from [OpenRouter Keys](https://openrouter.ai/keys).

### 3. Customize the FAQ

Edit `faq.txt` with your business information. The chatbot will answer questions **only** based on what's in this file.

### 4. Run the Chatbot

```bash
python chatbot.py
```

## How to Use

- Type your question and press Enter
- The bot will look up the answer in your FAQ using OpenRouter AI
- Type `exit` or `quit` to end the conversation

## Files

| File | Purpose |
|------|---------|
| `chatbot.py` | Main chatbot script |
| `faq.txt` | Your business FAQ content |
| `.env` | API key (not committed to Git) |
| `.env.example` | Template for `.env` |
| `requirements.txt` | Python dependencies |

## Tech Stack

- **OpenRouter API** (`openrouter/free` auto-router) — AI model provider
- **OpenAI Python SDK** — API client library
- **python-dotenv** — Environment variable management