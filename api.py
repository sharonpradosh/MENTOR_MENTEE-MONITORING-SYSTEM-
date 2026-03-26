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
    
import frappe

@frappe.whitelist()
def add_skill(student, skill):

    doc = frappe.get_doc("Student", student)

    doc.append("skills", {
        "skill_name": skill
    })

    doc.save()
    frappe.db.commit()

    return {"status": "success"}
    
@frappe.whitelist()
def add_message(student, subject, message):

    doc = frappe.get_doc("Student", student)

    doc.append("message", {
        "student_name": student,
        "student_subject": subject,
        "student_message": message,
        "date": frappe.utils.nowdate(),
        "time": frappe.utils.nowtime()
    })

    doc.save()
    frappe.db.commit()

    return {"status": "success"}
    
@frappe.whitelist()
def add_achievement(student, title, description, date):

    doc = frappe.get_doc("Student", student)

    doc.append("achievements", {
        "name1": title,
        "description": description,
        "date": date
    })

    doc.save()
    frappe.db.commit()

    return {"status": "success"}
    

from frappe.utils.pdf import get_pdf

@frappe.whitelist()
def download_student_report(student):

    # Fetch Student DocType
    student_doc = frappe.get_doc("Student", student)

    # Example logic
    full_name = student_doc.student_name
    email = student_doc.email
    department = student_doc.department
    semester = student_doc.semester
    phone = student_doc.phone

    html = f"""
    <h2>Student Report</h2>

    <p><b>Name:</b> {full_name}</p>
    <p><b>Email:</b> {email}</p>
    <p><b>Department:</b> {department}</p>
    <p><b>Semester:</b> {semester}</p>
    <p><b>Phone:</b> {phone}</p>
    """

    pdf = get_pdf(html)

    frappe.local.response.filename = "student_report.pdf"
    frappe.local.response.filecontent = pdf
    frappe.local.response.type = "download"
    

import frappe


def group_marks(rows):
    result = {}

    for r in rows:
        subject = r.subject

        if subject not in result:
            result[subject] = {
                "subject": subject,
                "series_1_marks": 0,
                "series_1_out_of": 0,
                "series_2_marks": 0,
                "series_2_out_of": 0
            }

        if r.series == "Series 1":
            result[subject]["series_1_marks"] = r.mark
            result[subject]["series_1_out_of"] = r.out_of

        elif r.series == "Series 2":
            result[subject]["series_2_marks"] = r.mark
            result[subject]["series_2_out_of"] = r.out_of

    return list(result.values())


import frappe

@frappe.whitelist()
def get_full_students(mentor_id):
    mentor = frappe.get_doc("Mentor", mentor_id)

    student_ids = [row.student_name for row in mentor.student_name]

    if not student_ids:
        return []

    students = frappe.get_all(
        "Student",
        filters={"name": ["in", student_ids]},
        fields=["name", "student_name", "email", "phone", "department"],
        ignore_permissions=True
    )

    result = []

    for s in students:
        doc = frappe.get_doc("Student", s.name)

        raw_marks = doc.performance or []
        marks = group_marks(raw_marks)

        meetings = []
        for m in (doc.meeting or []):
            meetings.append({
		    "student": doc.name,
		    "student_name": doc.student_name,

		    "date_of_meeting": m.date,
		    "time_of_meeting": m.time,
		    "meeting_type": m.meeting_name,   # match JS
		    "meeting_style": m.meeting_style,
		    "meeting_mentor": m.mentor_psycho_name,
		    "meeting_status": m.meeting_status,
            })

        result.append({
            "name": doc.name,
            "student_name": doc.student_name,
            "email": doc.email,
            "phone": doc.phone,
            "department": doc.department,
            "marks": marks,
            "meetings": meetings,
            "meeting_stats": {
                "total": len(meetings),
                "completed": len([m for m in meetings if m["meeting_status"] == "Completed"]),
                "upcoming": len([m for m in meetings if m["meeting_status"] == "Scheduled"])
            }
        })

    return result

import frappe

@frappe.whitelist()
def get_mentor_info(mentor_id):

    mentor = frappe.get_doc("Mentor", mentor_id)

    return {
        "name": mentor.name,
        "mentor_name": mentor.mentor_name,
        "email": mentor.email,
        "phone": mentor.phone,
        "department": mentor.department,
        "expertise": getattr(mentor, "expertise", ""),
        "experience_years": getattr(mentor, "experience_years", 0),
        "bio": getattr(mentor, "bio", "")
    }
    
import frappe

@frappe.whitelist()
def schedule_meeting(**kwargs):

    student = kwargs.get("student")
    date_of_meeting = kwargs.get("date_of_meeting")
    time_of_meeting = kwargs.get("time_of_meeting")
    meeting_type = kwargs.get("meeting_type")
    remarks = kwargs.get("remarks")
    source = kwargs.get("source")   # 🔥 from frontend

    if not student:
        frappe.throw("Student is required")

    # ✅ Decide based on page
    if source == "psycho":
        role_value = "psycho"
    else:
        role_value = ""

    doc = frappe.get_doc("Student", student)

    doc.append("meeting", {
        "date": date_of_meeting,
        "time": time_of_meeting,
        "meeting_name": meeting_type,
        "meeting_style": remarks or "",
        "mentor_psycho_name": role_value,
        "meeting_status": "Scheduled"
    })

    doc.save(ignore_permissions=True)
    frappe.db.commit()

    return {"status": "success"}

    
@frappe.whitelist()
def get_psychologist_info(psychologist_id):

    psy = frappe.get_doc("Psychologist", psychologist_id)

    return {
        "name": psy.name,
        "mentor_name": psy.psychologist_name,   # 👈 reuse mentor UI
        "email": psy.email,
        "phone": psy.phone,
        "department": getattr(psy, "specialization", "Psychologist"),
        "expertise": getattr(psy, "specialization", ""),
        "experience_years": getattr(psy, "experience_years", 0),
        "bio": getattr(psy, "bio", "")
    }
    
import frappe

@frappe.whitelist()
def get_psychologist_students(psychologist_id):

    psy = frappe.get_doc("Psychologist", psychologist_id)

    # Get student IDs from child table
    student_ids = [row.student_name for row in psy.student_name]

    if not student_ids:
        return []

    students = frappe.get_all(
        "Student",
        filters={"name": ["in", student_ids]},
        fields=["name", "student_name", "email", "phone", "department"],
        ignore_permissions=True
    )

    result = []

    for s in students:
        doc = frappe.get_doc("Student", s.name)

        # ===== MARKS =====
        raw_marks = doc.performance or []
        marks = group_marks(raw_marks)

        # ===== FILTER MEETINGS (ONLY "psycho") =====
        meetings = [
            {
                "student": doc.name,
                "date_of_meeting": m.date or "",
                "time_of_meeting": m.time or "",
                "meeting_type": m.meeting_name or "Session",
                "meeting_status": m.meeting_status or "Scheduled",
                "remarks": m.meeting_style or "",
                "psychologist": m.mentor_psycho_name or ""
            }
            for m in (doc.meeting or [])
            if m.mentor_psycho_name == "psycho"   # ✅ ONLY CONDITION
        ]

        # ===== STATS =====
        meeting_stats = {
            "total": len(meetings),
            "completed": len([m for m in meetings if m["meeting_status"] == "Completed"]),
            "upcoming": len([m for m in meetings if m["meeting_status"] == "Scheduled"])
        }

        # ===== RESULT =====
        result.append({
            "name": doc.name,
            "student_name": doc.student_name,
            "email": doc.email,
            "phone": doc.phone,
            "department": doc.department,
            "marks": marks,
            "meetings": meetings,
            "meeting_stats": meeting_stats
        })

    return result

import frappe

@frappe.whitelist()
def send_psychologist_report(student, psychologist, notes):

    try:
        # ✅ Get Psychologist doc
        psych = frappe.get_doc("Psychologist", psychologist)

        # ✅ Append into child table
        psych.append("student_name", {
            "student_name": student,   # 🔥 Link field (IMPORTANT)
            "mentor_note": notes
        })

        # ✅ Save
        psych.save(ignore_permissions=True)
        frappe.db.commit()

        return {
            "status": "success",
            "message": "Report sent successfully"
        }

    except Exception as e:
        frappe.log_error(frappe.get_traceback(), "Send Psychologist Report Error")

        return {
            "status": "error",
            "message": str(e)
        }
        
@frappe.whitelist()
def get_psychologists():
    return frappe.get_all(
        "Psychologist",
        fields=["name", "psychologist_name", "specialization"]
    )
    
@frappe.whitelist()
def get_mentor_reports():

    reports = []

    data = frappe.get_all("Psychologist", fields=["name"], ignore_permissions=True)

    for p in data:
        psych = frappe.get_doc("Psychologist", p.name)

        for row in psych.student_name:

            # 🔥 GET STUDENT NAME
            student_name = frappe.db.get_value(
                "Student",
                row.student_name,
                "student_name"
            )

            reports.append({
                "student": student_name or row.student_name,
                "note": row.mentor_note,
                "psychologist": psych.psychologist_name,
                "time": row.creation
            })

    return reports
    
import frappe

@frappe.whitelist(allow_guest=True)
def login():
    data = frappe.request.get_json()

    email = data.get("email")
    password = data.get("password")

    user = None
    user_type = None

    # 🔍 Check Psychologist
    user = frappe.get_value(
        "Psychologist",
        {"email": email},
        ["name", "email", "password"],
        as_dict=True
    )
    if user:
        user_type = "Psychologist"

    # 🔍 Check Student
    if not user:
        user = frappe.get_value(
            "Student",
            {"email": email},
            ["name", "email", "password"],
            as_dict=True
        )
        if user:
            user_type = "Student"

    # 🔍 Check Mentor
    if not user:
        user = frappe.get_value(
            "Mentor",
            {"email": email},
            ["name", "email", "password"],
            as_dict=True
        )
        if user:
            user_type = "Mentor"

    # 🔍 Check Admin ✅ FIXED
    if not user:
        user = frappe.get_value(
            "Admin_user",
            {"email": email},
            ["name", "email", "password"],
            as_dict=True
        )
        if user:
            user_type = "Admin"

    # ❌ No user found
    if not user:
        return {
            "success": False,
            "message": "User not found"
        }

    # 🔐 Password check
    if password == user.get("password"):
        return {
            "success": True,
            "message": "Login successful",
            "name": user.get("name"),  # doc ID
            "role": user_type
        }
    else:
        return {
            "success": False,
            "message": "Invalid password"
        }
        
@frappe.whitelist()
def get_admin_user():
    return frappe.get_all(
        "Admin_user",
        fields=["name1", "phone", "email"],  # ✅ safe
        limit=1
    )
    
import frappe

@frappe.whitelist()
def get_student_meetings():
    students = frappe.get_all(
        "Student",
        fields=["name"]
    )

    result = []

    for student in students:
        meetings = frappe.get_all(
            "upcoming_meetings",   # your child doctype
            filters={
                "parent": student.name,
                "parenttype": "Student"
            },
            fields=[
                "date",
                "time",
                "meeting_name",
                "meeting_style",
                "mentor_psycho_name",
                "meeting_status"
            ]
        )

        result.append({
            "student": student.name,
            "meetings": meetings
        })

    return result
