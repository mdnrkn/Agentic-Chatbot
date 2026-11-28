# Agentic Chatbot

An interactive chatbot built with LangGraph and Google Gemini. The project demonstrates a progressively enhanced Streamlit interface:

- A basic chat using one conversation thread
- Multiple in-memory conversation threads
- Persistent conversation history stored in SQLite

The conversation graph uses LangChain message types and streams Gemini responses back to the Streamlit UI.

## Features

- Streaming chat responses
- LangGraph conversation state management
- Human and AI message history
- Unique conversation threads
- In-memory checkpointing with `MemorySaver`
- Persistent SQLite checkpointing with `SqliteSaver`
- Conversation switching from the Streamlit sidebar
- Jupyter notebook for experimenting with the LangGraph workflow

## Tech Stack

- Python 3.11
- LangChain
- LangGraph
- Google Gemini
- Streamlit
- SQLite

## Prerequisites

- Python 3.11
- Conda or Python virtual environments
- A Google Gemini API key

## Setup

Clone the repository and enter the project directory:

```bash
git clone https://github.com/mdnrkn/Agentic-Chatbot.git
cd Agentic-Chatbot
```

Create and activate a Conda environment:

```bash
conda create -n agentic-chatbot python=3.11 -y
conda activate agentic-chatbot
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

Create a `.env` file in the project root and add your Gemini API key:

```env
GEMINI_API_KEY=your_api_key_here
```

Keep API keys private and do not commit the `.env` file.

## Run the Application

Choose one of the available Streamlit applications.

### Basic chat

Uses a fixed thread and in-memory conversation history:

```bash
streamlit run app_simple.py
```

### Multiple chat threads

Provides new-chat and conversation-switching controls. Threads remain in memory for the duration of the Streamlit process:

```bash
streamlit run app_thread.py
```

### Persistent chat history

Stores conversation checkpoints in `chatbot.db` and restores saved threads after a restart:

```bash
streamlit run app_db.py
```

Open the local URL printed by Streamlit, then enter a message in the chat input.

## Project Structure

| File | Purpose |
| --- | --- |
| `app_simple.py` | Basic Streamlit chat with a fixed thread |
| `app_thread.py` | Streamlit chat with multiple in-memory threads |
| `app_db.py` | Streamlit chat with persistent SQLite threads |
| `agentic_chatbot_backend.py` | LangGraph workflow using `MemorySaver` |
| `agentic_chatbot_db_backend.py` | LangGraph workflow using SQLite checkpoints |
| `chatbot.db` | SQLite conversation database |
| `chatbot_workflow.ipynb` | Notebook used for workflow experimentation |
| `requirements.txt` | Python dependencies |

## How It Works

1. Streamlit collects the user's message.
2. The message is converted to a LangChain `HumanMessage`.
3. LangGraph passes the conversation state to `chat_node`.
4. `ChatGoogleGenerativeAI` sends the message history to the Gemini model.
5. The response is added to the graph state and streamed through Streamlit.
6. A checkpointer saves the state by thread ID.

## Notebook

To open the workflow notebook:

```bash
pip install jupyter
jupyter notebook chatbot_workflow.ipynb
```

## Contributing

Contributions are welcome. To contribute:

1. Fork the repository.
2. Create a feature or bug-fix branch.
3. Make a focused change and test the relevant Streamlit app.
4. Open a pull request with a clear summary of the changes.
