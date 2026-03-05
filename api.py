import frappe

# ============================================
# REGISTRATION APIS (Your existing ones)
# ============================================

@frappe.whitelist(allow_guest=True)
def add_mentor(mentor_name, email, phone, department):
    """
    API to add a new mentor
    """
    try:
        doc = frappe.get_doc({
            "doctype": "Mentor",
            "mentor_name": mentor_name,
            "email": email,
            "phone": phone,
            "department": department
        })
        doc.insert(ignore_permissions=True)
        return {"status": "success", "message": "Mentor Added Successfully"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@frappe.whitelist(allow_guest=True)
def add_student(student_name, email, phone, course, department):
    """
    API to add a new student
    """
    try:
        doc = frappe.get_doc({
            "doctype": "Student",
            "student_name": student_name,
            "email": email,
            "phone": phone,
            "course": course,
            "department": department
        })
        doc.insert(ignore_permissions=True)
        return {"status": "success", "message": "Student Added Successfully"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

@frappe.whitelist(allow_guest=True)
def add_psychologist(psychologist_name, email, phone, specialization):
    """
    API to add a new psychologist
    """
    try:
        doc = frappe.get_doc({
            "doctype": "Psychologist",
            "psychologist_name": psychologist_name,
            "email": email,
            "phone": phone,
            "specialization": specialization
        })
        doc.insert(ignore_permissions=True)
        return {"status": "success", "message": "Psychologist Added Successfully"}
    except Exception as e:
        return {"status": "error", "message": str(e)}

# ============================================
# LOGIN API
# ============================================

@frappe.whitelist(allow_guest=True)
def login(email, role):
    """
    Simple login that checks if user exists
    """
    try:
        # Determine which doctype to query based on role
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

# ============================================
# PROFILE API
# ============================================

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
