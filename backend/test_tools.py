
from tools.database_tools import  ( get_employee , get_employee_tickets, get_project_details)

print("Employee Details:")
print(get_employee("E101"))

print("\nEmployee Tickets:")
print(get_employee_tickets("E101"))

print("\n3. Project Details")
print(get_project_details("P101"))
