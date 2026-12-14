
import json
from urllib import response

from ai import ask_ai
from tools.database_tools import (
    get_employee,
    get_employee_tickets,
    get_project_details
)


# Only these tools are allowed to execute.
AVAILABLE_TOOLS = {
    "get_employee": get_employee,
    "get_employee_tickets": get_employee_tickets,
    "get_project_details": get_project_details
}

TOOL_ARGUMENTS = {
    "get_employee": ["employee_id"],
    "get_employee_tickets": ["employee_id"],
    "get_project_details": ["project_id"]
}

TOOLS_DESCRIPTION = """
Available tools:

1. get_employee(employee_id)
   Get employee details.

2. get_employee_tickets(employee_id)
   Get all tickets assigned to an employee.

3. get_project_details(project_id)
   Get project details.

IMPORTANT: Use these exact database IDs. Never guess or create IDs.

Employees:
- Rahul = E101
- Priya = E102
- Arun = E103
- Sneha = E104

Projects:
- Phytool = P101
- HRMS = P102
- Hotel Booking = P103

Select the appropriate tool based on the user question.

Return JSON only:
{
    "tool": "tool_name",
    "arguments": {
        "employee_id": "E102"
    }
}

If no tool is needed, return:
{"tool": "none", "arguments": {}}
"""


def select_tool(user_question: str):

    prompt = f"""
You are an AI assistant that selects database tools.

{TOOLS_DESCRIPTION}

User question: {user_question}

Return only valid JSON.
"""

    response = ask_ai(prompt, response_format="json")
    # print("\nRaw Ollama Response:")
    # print(response)

    try:
        return json.loads(response)
    except json.JSONDecodeError:
        return {
            "tool": "none",
            "arguments": {},
            "error": "Invalid JSON returned by AI"
        }



def run_agent(user_question: str):
    
    # Step 1: Ask AI to select a tool
    decision = select_tool(user_question)

    tool_name = decision.get("tool")
    arguments = decision.get("arguments", {})

    # Step 2: Check whether a tool is required
    if tool_name == "none":
        return {
            "success": True,
            "message": "No database tool required."
        }

    # Step 3: Validate the selected tool
    if tool_name not in AVAILABLE_TOOLS:
        return {
            "success": False,
            "message": "Tool is not allowed."
        }

    # Step 4: Execute the selected Python tool
   # Step 4: Validate and execute the selected Python tool

    expected_arguments = TOOL_ARGUMENTS[tool_name]

    if not isinstance(arguments, dict):
        return {
            "success": False,
            "message": "Invalid tool arguments."
        }

    if set(arguments.keys()) != set(expected_arguments):
        return {
            "success": False,
            "message": "Invalid or missing tool arguments."
        }

    if not all(
        isinstance(value, str) and value.strip()
        for value in arguments.values()
    ):
        return {
            "success": False,
            "message": "Tool arguments must be non-empty strings."
        }

    try:
        result = AVAILABLE_TOOLS[tool_name](**arguments)
    except Exception:
        return {
            "success": False,
            "message": "Tool execution failed."
        }
    # Return database errors directly without asking AI

    if not result.get("success"):
        return {
            "success": False,
            "selected_tool": tool_name,
            "tool_result": result,
            "answer": result.get("message", "No records found.")
        }
    
    database_data = json.dumps(result, indent=2)
    # Step 5: Send database results back to AI
    prompt = f"""
    You are an AI assistant answering questions about company data.

    IMPORTANT RULES:
    1. Use ONLY the database result provided below.
    2. Never invent employee details, project information, or tickets.
    3. Never ignore records returned by the database.
    4. If multiple records are returned, include ALL records in your answer.
    5. For ticket questions, mention each ticket's title, status, and priority.
    6. For project questions, mention the project name, status, description, and team.
    7. If the database result contains no data, clearly say no records were found.
    8. Answer in simple, clear English.

    User question:
    {user_question}

    Actual database result:
    {database_data}

    Provide a complete and accurate answer.
    """


    # Step 6: Generate the final answer
    # Step 7: Generate the final answer

    if tool_name == "get_employee_tickets" and result.get("success"):

        tickets = result.get("data", [])

        final_answer = "Here are the assigned tickets:\n"

        for index, ticket in enumerate(tickets, start=1):
            final_answer += (
                f"\n{index}. {ticket['title']}"
                f"\n   Status: {ticket['status']}"
                f"\n   Priority: {ticket['priority']}\n"
            )

    elif tool_name == "get_project_details":

        project = result.get("data", {})

        team = ", ".join(project.get("team", []))

        final_answer = (
            f"Project: {project.get('name', 'Unknown')}\n"
            f"Status: {project.get('status', 'Unknown')}\n"
            f"Description: {project.get('description', 'Unknown')}\n"
            f"Team: {team}"
        )

    elif tool_name == "get_employee":

        employee = result.get("data", {})

        final_answer = (
            f"Name: {employee.get('name', 'Unknown')}\n"
            f"Role: {employee.get('role', 'Unknown')}"
        )

    else:
        final_answer = "Unable to format the database result."
    return {
        "success": True,
        "selected_tool": tool_name,
        "tool_result": result,
        "answer": final_answer
    }
