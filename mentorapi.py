import frappe

@frappe.whitelist(allow_guest=True)
def add_mentor(mentor_name, phn_no):
    try:
        doc = frappe.get_doc({
            "doctype": "Mentor",
            "mentor_name": mentor_name,
            "phn_no": phn_no
        })

        doc.insert(ignore_permissions=True)

        return {
            "status": "success",
            "message": "Mentor added successfully"
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Add Mentor Error")

        return {
            "status": "error",
            "message": str(e)
        }
