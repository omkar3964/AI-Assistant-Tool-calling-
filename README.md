# AI Personal Assistant with LangChain Tool Calling

A beginner-friendly educational project demonstrating how an LLM can call tools to perform actions instead of only generating text.

This project is designed for learning and teaching LangChain and Generative AI. The code is intentionally kept simple so each concept can be understood and explained step by step.

## Project Overview

The assistant understands natural-language requests and can:

- Book meetings (saved to a local CSV file).
- Manage todos (add, update, and list tasks).
- Book simulated flights.
- Place simulated shopping orders.

**Note:** Nothing connects to real external APIs. Every tool is a Python function with deterministic business logic and local file storage.

## Architecture

```text
User Message
      ↓
Conversation Memory
      ↓
LLM
      ↓
Tool Selection
      ↓
Tool Arguments
      ↓
Python Tool
      ↓
Deterministic Business Logic
      ↓
Tool Result
      ↓
LLM
      ↓
Final Response
```

### Important Distinction

| Operation | Responsibility |
|---|---|
| Decide which tool to call | LLM |
| Generate tool arguments | LLM |
| Execute the actual action | Python tool |
| Update CSV files | Python tool |
| Generate final response | LLM |

**The LLM decides. The Python tool executes.**

## Why Tools?

### Without Tools
- The LLM only generates text.
- It might say "Meeting booked", but nothing actually happens.

### With Tools
- The LLM selects an appropriate tool.
- It generates the required arguments.
- A Python function executes the action.
- The function updates the local CSV file and returns a result.
- The LLM communicates that result to the user.

That is the core concept demonstrated by this project.

## Available Tools

| Tool | Purpose | Required Information |
|---|---|---|
| `book_meeting` | Book a meeting | participants, date, time |
| `add_task` | Add a todo item | task_name |
| `update_task_status` | Change task status | task_name, status |
| `list_tasks` | Show tasks | Optional status filter |
| `book_flight` | Simulate a flight booking | destination, date, time |
| `place_order` | Simulate a shopping order | List of items with name and quantity |

If required information is missing, the assistant asks a clarification question instead of inventing values.

## Project Structure

```text
ai-personal-assistant/
│
├── .env.example
├── .gitignore
├── README.md
├── requirements.txt
├── app.py
│
├── data/
│   ├── todo.csv
│   ├── meetings.csv
│   ├── flight_bookings.csv
│   └── orders.csv
│
├── prompts/
│   └── assistant_prompt.txt
│
└── src/
    ├── llm.py
    ├── tools.py
    ├── memory.py
    └── assistant.py
```

## File Responsibilities

| File | Responsibility |
|---|---|
| `app.py` | Terminal chat interface; reads user input and displays responses. |
| `src/llm.py` | Loads environment variables and creates the OpenAI or Gemini chat model. |
| `src/tools.py` | Defines Python tools and implements CSV-based business logic. |
| `src/memory.py` | Maintains conversation history using a simple Python list. |
| `src/assistant.py` | Connects the LLM, tools, and memory and manages the tool-calling loop. |
| `prompts/assistant_prompt.txt` | Stores the assistant's system instructions. |
| `data/` | Stores local CSV files for application data. |

## Setup

### 1. Create a Python Environment

Python 3.10+ is required. Python 3.11 or 3.12 is recommended.

```bash
cd ai-personal-assistant

python -m venv .venv
```

Activate the environment:

**Windows (PowerShell)**

```powershell
.venv\Scripts\Activate.ps1
```

**macOS / Linux**

```bash
source .venv/bin/activate
```

### 2. Get an API Key

Choose one LLM provider:

- **OpenAI:** https://platform.openai.com/api-keys
- **Gemini:** https://aistudio.google.com/apikey

### 3. Configure Environment Variables

Create your `.env` file from the example:

**Windows (PowerShell)**

```powershell
copy .env.example .env
```

**macOS / Linux**

```bash
cp .env.example .env
```

Add your provider configuration:

```env
# Choose: openai or gemini
LLM_PROVIDER=openai

OPENAI_API_KEY=your_openai_api_key_here
OPENAI_MODEL=gpt-4o-mini

GEMINI_API_KEY=your_gemini_api_key_here
GEMINI_MODEL=gemini-2.0-flash
```

Choose your provider:

- For OpenAI, set `LLM_PROVIDER=openai` and configure `OPENAI_API_KEY`.
- For Gemini, set `LLM_PROVIDER=gemini` and configure `GEMINI_API_KEY`.

The `src/llm.py` module reads these variables and creates the corresponding chat model.

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

## Running the Project

Start the assistant:

```bash
python app.py
```

Example terminal output:

```text
========================================
       AI PERSONAL ASSISTANT
========================================

Type 'exit' or 'quit' to leave.

You: Book a meeting with Rahul tomorrow at 3 PM.

[Tool Call]
Tool: book_meeting
Arguments:
{
    "participants": ["Rahul"],
    "date": "2026-08-26",
    "time": "15:00"
}

[Tool Result]
Meeting booked successfully.
...

Assistant: Meeting booked successfully.
Meeting ID: MTG-1024 ...

You: exit

Goodbye!
```

*The date and tool output above are illustrative examples.*

## Example Conversations

### 1. Complete Meeting Request

```text
You: Book a meeting with Rahul tomorrow at 3 PM.

Assistant: Meeting booked successfully.
```

### 2. Missing Meeting Information

```text
You: Book a meeting tomorrow at 3 PM.

Assistant: Who would you like to meet with?
```

### 3. Add a Todo

```text
You: Add 'Prepare tool calling lecture' to my task list.

Assistant: Task added successfully.
```

### 4. Update Task Status

```text
You: Mark the tool calling lecture as completed.

Assistant: Task status updated to completed.
```

### 5. List Pending Tasks

```text
You: Show me all my pending tasks.

Assistant: Here are your pending tasks...
```

### 6. Flight Booking

```text
You: Book me a flight to Delhi on September 15 at 10 AM.

Assistant: Your simulated flight booking is confirmed.
```

### 7. Missing Flight Information

```text
You: Book me a flight to Delhi.

Assistant: What date and time would you prefer?
```

### 8. Shopping Order

```text
You: Buy two notebooks, one pack of blue pens and a laptop sleeve.

Assistant: Your simulated shopping order has been placed.
```

### 9. Multiple Tool Requests

```text
You: Show my pending tasks and book a meeting with Rahul tomorrow at 3 PM.

Assistant: Retrieves pending tasks and processes the meeting booking.
```

### 10. Follow-up Using Conversation Memory

```text
You: Add 'Finish the RAG project' to my task list.

Assistant: Task added successfully.

You: Mark that as completed.

Assistant: Task status updated to completed.
```

## Educational Learning Flow

This project demonstrates the following LangChain concepts:

1. Define a normal Python function.
2. Convert it into a LangChain tool using `@tool`.
3. Provide tools to the LLM using `bind_tools()`.
4. Receive a natural-language user request.
5. Let the LLM decide which tool to call.
6. Generate structured tool arguments.
7. Execute the Python function.
8. Return the tool result to the LLM.
9. Generate the final natural-language response.
10. Maintain conversation history using memory.

**Important files to understand:**

- `src/tools.py` — Python functions that perform the actual actions.
- `src/assistant.py` — Connects the LLM with tools and manages the tool-calling loop.
- `src/memory.py` — Maintains conversation history.
- `src/llm.py` — Configures the LLM provider.

Tool-call logs printed in the terminal help learners understand what happens internally.

## Future Improvements

The following features are intentionally excluded from Version 1:

- Real calendar integrations.
- Real flight and airline APIs.
- Real shopping APIs.
- User authentication.
- Database integration.
- Model Context Protocol (MCP).
- LangGraph workflows.
- Human approval steps.
- Web interface using Streamlit or FastAPI.

### Version 1 Focus

**LangChain Tool Calling + Conversation Memory + Deterministic Python Tools**

## License

Educational and demonstration project. Use freely for learning and teaching.