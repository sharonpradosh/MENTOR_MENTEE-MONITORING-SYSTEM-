import frappe

@frappe.whitelist(allow_guest=True)
def add_student(student_name, email, phone, course, department):
    doc = frappe.get_doc({
        "doctype": "Student",
        "student_name": student_name,
        "email": email,
        "phone": phone,
        "course": course,
        "department": department
    })
    doc.insert(ignore_permissions=True)
    return "Student Added Successfully"
