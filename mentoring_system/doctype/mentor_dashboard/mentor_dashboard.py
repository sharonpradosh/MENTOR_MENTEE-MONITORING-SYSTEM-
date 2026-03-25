# Copyright (c) 2026, Project Group 15 and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MentorDashboard(Document):
    def before_save(self):
        self.update_stats()

    def update_stats(self):
        if not self.mentor:
            return

        # Count students assigned to this mentor
        self.total_students = frappe.db.count("Student", {"mentor": self.mentor})

        # Count all meetings for this mentor
        self.total_meetings = frappe.db.count("Mentor Meeting", {"mentor": self.mentor})

        # Count meetings this month
        import datetime
        today = datetime.date.today()
        month_start = today.replace(day=1).strftime("%Y-%m-%d")
        month_end = today.strftime("%Y-%m-%d")
        self.meetings_this_month = frappe.db.count(
            "Mentor Meeting",
            {
                "mentor": self.mentor,
                "date_of_meeting": ("between", [month_start, month_end]),
            },
        )

        # Count upcoming meetings
        self.upcoming_meetings = frappe.db.count(
            "Mentor Meeting",
            {
                "mentor": self.mentor,
                "date_of_meeting": (">=", today.strftime("%Y-%m-%d")),
                "meeting_status": ("!=", "Cancelled"),
            },
        )
