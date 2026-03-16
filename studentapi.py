import frappe

@frappe.whitelist(allow_guest=True)
def add_student(student_name, phone_no):

    doc = frappe.get_doc({
        "doctype": "Student",
        "student_name": student_name,
        "phone_no": phone_no
    })

    doc.insert(ignore_permissions=True)

    return "Student Added Successfully"
