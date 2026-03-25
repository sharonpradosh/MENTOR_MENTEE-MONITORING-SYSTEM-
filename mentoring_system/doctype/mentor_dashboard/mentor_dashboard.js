// Copyright (c) 2026, Project Group 15 and contributors
// For license information, please see license.txt

frappe.ui.form.on("Mentor Dashboard", {
    refresh(frm) {
        // Add a button to manually refresh stats
        frm.add_custom_button(__("Refresh Stats"), function () {
            frm.save();
            frappe.show_alert({ message: __("Stats updated!"), indicator: "green" });
        });

        // Add button to open the web dashboard
        frm.add_custom_button(__("Open Web Dashboard"), function () {
            window.open("/mentor-dashboard", "_blank");
        });
    },

    mentor(frm) {
        // Auto-save to refresh stats when mentor changes
        if (frm.doc.mentor && !frm.is_new()) {
            frm.save();
        }
    },
});
