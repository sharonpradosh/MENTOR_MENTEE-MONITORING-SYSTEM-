# In your api.py file
import frappe

@frappe.whitelist(allow_guest=True)
def login(email, role):
    """
    Simple login that just checks if user exists
    """
    try:
        if role == "mentor":
            doctype = "Mentor"
            name_field = "mentor_name"
        elif role == "student":
            doctype = "Student"
            name_field = "student_name"
        elif role == "psychologist":
            doctype = "Psychologist"
            name_field = "psychologist_name"
        else:
            return {"status": "error", "message": "Invalid role"}
        
        # Check if user exists with this email
        users = frappe.get_all(
            doctype,
            filters={"email": email},
            fields=["name", name_field, "email"]
        )
        
        if users and len(users) > 0:
            user = users[0]
            return {
                "status": "success",
                "message": "Login successful",
                "user": {
                    "name": user[name_field],
                    "email": user.email,
                    "role": role
                }
            }
        else:
            return {"status": "error", "message": "User not found"}
            
    except Exception as e:
        return {"status": "error", "message": str(e)}
