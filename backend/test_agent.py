
from agent import run_agent, select_tool

# question = "Show me all tickets assigned to Priya."

# # decision = select_tool(question)

# result = run_agent(question)

# # print("AI Decision:")
# # print(decision)

# print("Agent Result:")
# print(result)

# print("\nFinal AI Answer:")
# print(result.get("answer"))

questions = [
    "Show me all tickets assigned to Priya.",
    "Give me details about the Phytool project.",
    "Show me the employee details for E999."
]

for question in questions:
    print("\nQuestion:", question)
    result = run_agent(question)
    print("Result:", result)