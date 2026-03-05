import frappe

@frappe.whitelist(allow_guest=True)
def add_mentor(mentor_name, email, phone, department):
    doc = frappe.get_doc({
        "doctype": "Mentor",
        "mentor_name": mentor_name,
        "email": email,
        "phone": phone,
        "department": department
    })
    doc.insert(ignore_permissions=True)
    return "Mentor Added Successfully"
