# AI IT Support Agent

This repository contains:
1. A **Mock IT Admin Panel** built with Flask.
2. An **AI Support Agent** powered by `browser-use` and `langchain-groq` which executes natural-language IT tasks via the browser UI.

## Setup Instructions

### 1. Requirements
- Python 3.11+
- Ensure you have a Groq API Key

### 2. Install Dependencies
```bash
pip install -r requirements.txt
python -m playwright install --with-deps
```

### 3. Environment Variables
Rename `.env.example` to `.env` and paste your API key:
```env
GROQ_API_KEY=your_real_key_here
```

### 4. Running the Mock Admin Panel
Open a terminal and start the Flask server:
```bash
cd mock_admin
python app.py
```
The server will be available at `http://127.0.0.1:5000`. Leave this running.

### 5. Running the AI Agent
Open a *new* terminal, ensure your environment is loaded, and run the agent with a task.

Example Tasks:
```bash
# Simple task
python run_agent.py "Reset password for john@company.com to 'secure123'"

# Multi-step task with conditional logic
python run_agent.py "Check if jane.doe@company.com exists. If not, create her. Assign her a Premium license."
```
