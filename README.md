MongoDB AI Agent with Tools

1. Project Overview

This project demonstrates how to build an AI Agent that can understand user questions, select appropriate database tools, execute them through Python, and return accurate responses.

The application uses:

Python – Agent logic and tool execution.

Ollama – Runs the local AI model.

Llama 3.2 (1B) – Understands questions and selects tools.

FastAPI – Exposes the agent through REST APIs.

MongoDB – Stores employee, project, and ticket information.

2. Architecture

User Question
↓
FastAPI
↓
AI Agent
↓
Ollama Model – Selects an appropriate tool
↓
Python Tool Validation and Execution
↓
MongoDB
↓
Python formats the database result
↓
Response to User

Important: The AI model does not directly access MongoDB. Python executes only the tools explicitly registered in the application.

3. Available Database Tools

Tool

Description

get_employee

Retrieves employee details using employee ID

get_employee_tickets

Retrieves tickets assigned to an employee

get_project_details

Retrieves project details using project ID

All three tools perform read-only database operations.

4. Project Structure

mongodb-ai-agent-poc/
│
├── backend/
│   ├── tools/
│   │   ├── __init__.py
│   │   └── database_tools.py
│   │
│   ├── main.py
│   ├── database.py
│   ├── ai.py
│   ├── agent.py
│   ├── test_agent.py
│   ├── test_ai.py
│   ├── test_tools.py
│   ├── requirements.txt
│   └── .env
│
├── README.md
└── .gitignore

5. Prerequisites

Install the following:

Python 3.12 or later

MongoDB

Ollama

Git

Download the Ollama model:

ollama pull llama3.2:1b

Make sure MongoDB and Ollama are running before starting the application.

6. Environment Configuration

Create a .env file inside the backend directory:

MONGODB_URI=mongodb://localhost:27017
MONGODB_DATABASE=mongodb_ai_assistant

The application connects to the existing local MongoDB database.

Do not commit .env or other secret configuration files to GitHub.

7. Installation

Clone the repository:

git clone <YOUR_GITHUB_REPOSITORY_URL>

Navigate to the backend:

cd mongodb-ai-agent-poc/backend

Create a virtual environment:

python -m venv venv

Activate it:

.\venv\Scripts\Activate.ps1

Install dependencies:

pip install -r requirements.txt

8. Run the Application

Start the FastAPI server from the backend directory:

uvicorn main:app --reload

Application URL:

http://127.0.0.1:8000

Swagger API documentation:

http://127.0.0.1:8000/docs

9. API Usage

Endpoint

POST /chat

Request:

{
  "question": "Show me all tickets assigned to Priya."
}

Example questions:

Show me Rahul's details.

Show me all tickets assigned to Priya.

Give me details about the Phytool project.

Show me the employee details for E999.

The response includes the selected tool, database result, and final answer.

10. Testing

Run the independent database tool tests:

python test_tools.py

Run the AI integration test:

python test_ai.py

Run the agent tests:

python test_agent.py

11. Safety Considerations

Only registered tools can be executed.

Tool arguments are validated before execution.

Database tools are read-only.

Invalid or missing records are handled without inventing database information.

Python formats database results to ensure accurate output.

Environment variables and virtual environments are excluded from Git.

Note: This is a learning proof of concept, not a production-ready system. Production deployment would require additional authentication, authorization, access controls, input validation, logging, monitoring, and stronger error handling.

12. Learning Outcomes

Through this POC, the following concepts were explored:

AI models and AI agents.

Tool/function calling.

Connecting an AI model to MongoDB through Python.

Dynamic tool selection and execution.

FastAPI integration.

Tool argument validation.

AI hallucination prevention through deterministic response formatting.

Basic application security considerations.