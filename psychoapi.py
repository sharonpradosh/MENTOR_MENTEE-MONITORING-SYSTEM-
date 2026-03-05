import frappe

@frappe.whitelist(allow_guest=True)
def add_psychologist(psychologist_name, specialization, email, phone):

    doc = frappe.new_doc("Psychologist")

    doc.psychologist_name = psychologist_name
    doc.specialization = specialization
    doc.phone = phone
    doc.email = email   

    doc.insert(ignore_permissions=True)
    frappe.db.commit()

    return "Psychologist Added Successfully"
