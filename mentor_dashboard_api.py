import frappe
@frappe.whitelist()

def get_mentor_dashboard_data():

    user = frappe.session.user
    print("LOGGED USER:", user)

    mentor = frappe.get_all(
        "Mentor",
        fields=[
            "name",
            "mentor_name",
            "email",
            "department",
            "phone",
            "expertise",
            "experience_years",
            "bio",
            "linked_user"
        ]
    )

    print("ALL MENTORS:", mentor)

    # ✅ manually match
    mentor_doc = None
    for m in mentor:
        if m.get("linked_user") == user:
            mentor_doc = m
            break

    if not mentor_doc:
        frappe.throw(f"No Mentor linked to user: {user}")

    return {
        "mentor": mentor_doc,
        "students": [],
        "meetings": [],
        "psychologists": [],
        "stats": {
            "total_students": 0,
            "at_risk_count": 0,
            "completed_meetings": 0,
            "upcoming_meetings": 0
        }
    }
