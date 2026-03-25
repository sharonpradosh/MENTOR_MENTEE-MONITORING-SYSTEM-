# Copyright (c) 2026, Project Group 15 and contributors
# For license information, please see license.txt

import frappe
from frappe.model.document import Document


class MentorMeeting(Document):
    def before_save(self):
        # Auto-set title for readability
        if self.student and self.date_of_meeting:
            student_name = frappe.db.get_value("Student", self.student, "student_name")
            self.title = f"{student_name} - {self.date_of_meeting}"
