import frappe

# ============================================
# REGISTRATION APIS
# ============================================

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

    return {"status": "success", "message": "Mentor Added Successfully"}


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

    return {"status": "success", "message": "Student Added Successfully"}


@frappe.whitelist(allow_guest=True)
def add_psychologist(psychologist_name, email, phone, specialization):

    doc = frappe.get_doc({
        "doctype": "Psychologist",
        "psychologist_name": psychologist_name,
        "email": email,
        "phone": phone,
        "specialization": specialization
    })

    doc.insert(ignore_permissions=True)

    return {"status": "success", "message": "Psychologist Added Successfully"}


# ============================================
# LOGIN API
# ============================================

@frappe.whitelist(allow_guest=True)
def login(email, role):

    role_map = {
        "mentor": ("Mentor", "mentor_name"),
        "student": ("Student", "student_name"),
        "psychologist": ("Psychologist", "psychologist_name")
    }

    if role not in role_map:
        return {"status": "error", "message": "Invalid role"}

    doctype, name_field = role_map[role]

    user = frappe.get_all(
        doctype,
        filters={"email": email},
        fields=["name", name_field, "email"],
        limit=1
    )

    if not user:
        return {"status": "error", "message": "User not found"}

    user = user[0]

    return {
        "status": "success",
        "user": {
            "docname": user.name,
            "name": user[name_field],
            "email": user.email,
            "role": role
        }
    }


# ============================================
# STUDENT DASHBOARD
# ============================================

@frappe.whitelist()
def get_student_dashboard(email):

    student = frappe.get_doc("Student", {"email": email})

    meetings = frappe.get_all(
        "Meeting",
        filters={"student": student.name},
        fields=["meeting_date", "meeting_time", "remarks"]
    )

    return {
        "student": {
            "student_name": student.student_name,
            "email": student.email,
            "department": student.department,
            "course": student.course
        },
        "meetings": meetings
    }


# ============================================
# MENTOR DASHBOARD
# ============================================

@frappe.whitelist()
def get_mentor_dashboard(email):

    mentor = frappe.get_doc("Mentor", {"email": email})

    students = frappe.get_all(
        "Student",
        filters={"mentor": mentor.name},
        fields=["name", "student_name", "department", "severe_issue"]
    )

    meetings = frappe.get_all(
        "Meeting",
        filters={"mentor": mentor.name},
        fields=["student", "meeting_date", "meeting_time", "remarks"]
    )

    return {
        "mentor": mentor.mentor_name,
        "students": students,
        "meetings": meetings
    }


# ============================================
# PSYCHOLOGIST DASHBOARD
# ============================================

@frappe.whitelist()
def get_psychologist_dashboard(email):

    psy = frappe.get_doc("Psychologist", {"email": email})

    meetings = frappe.get_all(
        "Meeting",
        filters={"psychologist": psy.name},
        fields=["student", "meeting_date", "meeting_time", "remarks"]
    )

    students = frappe.get_all(
        "Student",
        filters={"severe_issue": 1},
        fields=["student_name", "department"]
    )

    return {
        "psychologist": psy.psychologist_name,
        "meetings": meetings,
        "students": students
    }


# ============================================
# ADD MEETING
# ============================================

@frappe.whitelist()
def add_meeting(student, mentor, meeting_date, meeting_time, remarks):

    doc = frappe.get_doc({
        "doctype": "Meeting",
        "student": student,
        "mentor": mentor,
        "meeting_date": meeting_date,
        "meeting_time": meeting_time,
        "remarks": remarks
    })

    doc.insert()

    return {"status": "success", "message": "Meeting Added"}
