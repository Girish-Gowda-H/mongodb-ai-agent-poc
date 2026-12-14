
from database import db


def get_employee(employee_id: str):
    """
    Fetch employee details using employee ID.
    """

    employee = db.employees.find_one(
        {"_id": employee_id},
        {"_id": 0}
    )

    if not employee:
        return {
            "success": False,
            "message": f"Employee {employee_id} not found"
        }

    return {
        "success": True,
        "data": employee
    }


def get_employee_tickets(employee_id: str):
    """
    Fetch all tickets assigned to a specific employee.
    """

    tickets = list(
        db.tickets.find(
            {"assigned_to": employee_id},
            {"_id": 0}
        )
    )

    if not tickets:
        return {
            "success": False,
            "message": f"No tickets found for employee {employee_id}"
        }

    return {
        "success": True,
        "count": len(tickets),
        "data": tickets
    }

def get_project_details(project_id: str):
    """
    Fetch project details using project ID.
    """

    project = db.projects.find_one(
        {"_id": project_id},
        {"_id": 0}
    )

    if not project:
        return {
            "success": False,
            "message": f"Project {project_id} not found"
        }

    return {
        "success": True,
        "data": project
    }
