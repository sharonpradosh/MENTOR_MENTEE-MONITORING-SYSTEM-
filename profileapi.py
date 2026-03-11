@frappe.whitelist(allow_guest=True)
def get_profile(email, role):
    """
    Get complete profile details based on role
    """
    try:
        if role == "mentor":
            doctype = "Mentor"
        elif role == "student":
            doctype = "Student"
        elif role == "psychologist":
            doctype = "Psychologist"
        else:
            return {"status": "error", "message": "Invalid role"}
        
        users = frappe.get_all(
            doctype,
            filters={"email": email},
            fields=["*"]  # Get all fields
        )
        
        if users and len(users) > 0:
            return {
                "status": "success",
                "user": users[0],
                "role": role
            }
        else:
            return {"status": "error", "message": "User not found"}
            
    except Exception as e:
        return {"status": "error", "message": str(e)}
