document.addEventListener('DOMContentLoaded', () => {
    // ==========================================
    // Mobile Sidebar Toggle
    // ==========================================
    const createMobileToggle = () => {
        const topbarActions = document.querySelector('.topbar-actions');
        const sidebar = document.querySelector('.sidebar');

        if (topbarActions && sidebar && !document.querySelector('.mobile-toggle')) {
            const toggleBtn = document.createElement('button');
            toggleBtn.className = 'icon-btn mobile-toggle';
            toggleBtn.setAttribute('aria-label', 'Toggle Sidebar');
            toggleBtn.innerHTML = '<i class="ph ph-list"></i>';

            const updateVisibility = () => {
                if (window.innerWidth <= 1024) {
                    toggleBtn.style.display = 'flex';
                } else {
                    toggleBtn.style.display = 'none';
                    sidebar.classList.remove('open');
                }
            };

            updateVisibility();
            window.addEventListener('resize', updateVisibility);

            toggleBtn.addEventListener('click', () => {
                sidebar.classList.toggle('open');
            });

            topbarActions.prepend(toggleBtn);
        }
    };

    createMobileToggle();

// ==========================================
    // Download Report Button
    // ==========================================
   const btnDownloadReport = document.getElementById("btn-download-report");

if (btnDownloadReport) {
    btnDownloadReport.addEventListener("click", function () {
        const student = this.dataset.student;
        window.open(`/api/method/mentoring_system.api.download_student_report?student=${encodeURIComponent(student)}`);
    });
}
    
    // ==========================================
    // Performance Chart
    // ==========================================
    const examChartCanvas = document.getElementById("seriesExamChart");

if (examChartCanvas && typeof performanceData !== "undefined") {

    const subjects = {};
    const seriesSet = new Set();

    performanceData.forEach(row => {

        seriesSet.add(row.series);

        if (!subjects[row.subject]) {
            subjects[row.subject] = {};
        }

        subjects[row.subject][row.series] = row.mark;

    });

    const seriesLabels = Array.from(seriesSet).sort();

    const datasets = Object.keys(subjects).map(subject => ({
        label: subject,
        data: seriesLabels.map(series => subjects[subject][series] || 0),
        tension: 0.4,
        borderWidth: 3,
        fill: false
    }));

    new Chart(examChartCanvas, {
        type: "line",
        data: {
            labels: seriesLabels,
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: false
        }
    });

}

    // ==========================================
    // Generic Modal Helpers
    // ==========================================
    const openModal = (modal) => {
        if (modal) modal.classList.add('active');
    };

    const closeModal = (modal) => {
        if (modal) modal.classList.remove('active');
    };

    const setupOverlayClose = (modal) => {
        if (!modal) return;

        modal.addEventListener('click', (e) => {
            if (e.target === modal) {
                closeModal(modal);
            }
        });
    };

    // ==========================================
    // Achievement Modal
    // ==========================================
    const achievementModal = document.getElementById('add-achievement-modal');
    const btnAddAchievement = document.getElementById('btn-add-achievement');
    const closeAchievementBtn = document.querySelector('.close-modal-btn');
    const cancelAchievementBtn = document.querySelector('.cancel-modal-btn');
    const achievementForm = document.getElementById('add-achievement-form');
    const achievementsTimeline = document.getElementById('achievements-timeline');

    if (btnAddAchievement) {
        btnAddAchievement.addEventListener('click', () => openModal(achievementModal));
    }

    if (closeAchievementBtn) {
        closeAchievementBtn.addEventListener('click', () => closeModal(achievementModal));
    }

    if (cancelAchievementBtn) {
        cancelAchievementBtn.addEventListener('click', () => closeModal(achievementModal));
    }

    setupOverlayClose(achievementModal);

    const formatDate = (dateString) => {
        const date = new Date(dateString);
        return date.toLocaleDateString('en-US', {
            year: 'numeric',
            month: 'long',
            day: 'numeric'
        });
    };

    const getAchievementIcon = (type) => {
        const iconMap = {
            trophy: 'ph-fill ph-trophy',
            certificate: 'ph-fill ph-certificate',
            star: 'ph-fill ph-star'
        };
        return iconMap[type] || 'ph-fill ph-star';
    };

    if (achievementForm && achievementsTimeline) {
        achievementForm.addEventListener("submit", function(e){

    e.preventDefault();

    const student = document.getElementById("student-docname").value;

    const title = document.getElementById("ach-title").value.trim();
    const date = document.getElementById("ach-date").value;
    const desc = document.getElementById("ach-desc").value.trim();

    if (!title || !date || !desc) return;

    fetch("/api/method/mentoring_system.api.add_achievement", {
        method: "POST",
        headers: {
            "Content-Type": "application/json",
            "X-Frappe-CSRF-Token": frappe.csrf_token
        },
        body: JSON.stringify({
            student: student,
            title: title,
            description: desc,
            date: date
        })
    })
    .then(res => res.json())
    .then(data => {

        if (data.message.status === "success") {

            const timelineItem = document.createElement("div");

            timelineItem.className = "timeline-item";

            timelineItem.innerHTML = `
                <div class="timeline-icon trophy">
                    <i class="ph-fill ph-trophy"></i>
                </div>

                <div class="timeline-content">
                    <div class="timeline-date">${formatDate(date)}</div>
                    <h4>${title}</h4>
                    <p>${desc}</p>
                </div>
            `;

            achievementsTimeline.prepend(timelineItem);

            achievementForm.reset();
            closeModal(achievementModal);

            alert("Achievement added successfully");

        }

    })
    .catch(err=>{
        console.error(err);
        alert("Error saving achievement");
    });

});
    }

    // ==========================================
    // Skills Modal
    // ==========================================
    const skillModal = document.getElementById('add-skill-modal');
    const btnAddSkill = document.getElementById('btn-add-skill');
    const closeSkillBtn = document.querySelector('.close-skill-modal');
    const cancelSkillBtn = document.querySelector('.cancel-skill-modal');
    const skillForm = document.getElementById('add-skill-form');
    const skillsList = document.getElementById('skills-list');

    if (btnAddSkill) {
        btnAddSkill.addEventListener('click', () => openModal(skillModal));
    }

    if (closeSkillBtn) {
        closeSkillBtn.addEventListener('click', () => closeModal(skillModal));
    }

    if (cancelSkillBtn) {
        cancelSkillBtn.addEventListener('click', () => closeModal(skillModal));
    }

    setupOverlayClose(skillModal);

  if (skillForm && skillsList) {

    skillForm.addEventListener("submit", function(e){

        e.preventDefault();

        const skillName = document.getElementById("skill-name").value.trim();
        const student = document.getElementById("student-docname").value;

        if (!skillName) return;

        fetch(`/api/method/mentoring_system.api.add_skill`, {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-Frappe-CSRF-Token": frappe.csrf_token
            },
            body: JSON.stringify({
                student: student,
                skill: skillName
            })
        })
        .then(res => res.json())
        .then(data => {

            // Add skill visually
            const skillTag = document.createElement("span");
            skillTag.className = "skill-tag";
            skillTag.textContent = skillName;

            skillsList.appendChild(skillTag);

            skillForm.reset();
            closeModal(skillModal);

            alert("Skill added successfully");

        })
        .catch(err => {
            console.error(err);
            alert("Error saving skill");
        });

    });

}

    // ==========================================
    // Contact Mentor Modal
    // ==========================================
    const contactMentorModal = document.getElementById('contact-mentor-modal');
    const btnContactMentor = document.getElementById('btn-contact-mentor');
    const btnOpenContactMentor = document.getElementById('btn-open-contact-mentor');
    const closeContactBtn = document.querySelector('.close-contact-modal');
    const cancelContactBtn = document.querySelector('.cancel-contact-modal');
    const contactMentorForm = document.getElementById('contact-mentor-form');

    if (btnContactMentor) {
        btnContactMentor.addEventListener('click', () => openModal(contactMentorModal));
    }

    if (btnOpenContactMentor) {
        btnOpenContactMentor.addEventListener('click', () => openModal(contactMentorModal));
    }

    if (closeContactBtn) {
        closeContactBtn.addEventListener('click', () => closeModal(contactMentorModal));
    }

    if (cancelContactBtn) {
        cancelContactBtn.addEventListener('click', () => closeModal(contactMentorModal));
    }

    setupOverlayClose(contactMentorModal);

if (contactMentorForm) {

    contactMentorForm.addEventListener("submit", function(e){

        e.preventDefault();

        const student = document.getElementById("student-docname").value;
        const subject = document.getElementById("contact-subject").value.trim();
        const message = document.getElementById("contact-message").value.trim();

        if (!subject || !message) return;

        fetch("/api/method/mentoring_system.api.add_message", {
            method: "POST",
            headers: {
                "Content-Type": "application/json",
                "X-Frappe-CSRF-Token": frappe.csrf_token
            },
            body: JSON.stringify({
                student: student,
                subject: subject,
                message: message
            })
        })
        .then(res => res.json())
        .then(data => {

            if (data.message.status === "success") {

                alert("Message sent successfully");

                contactMentorForm.reset();
                closeModal(contactMentorModal);

            }

        })
        .catch(err=>{
            console.error(err);
            alert("Error sending message");
        });

    });

}

    // ==========================================
    // ESC Key Close for All Modals
    // ==========================================
    document.addEventListener('keydown', (e) => {
        if (e.key === 'Escape') {
            closeModal(achievementModal);
            closeModal(skillModal);
            closeModal(contactMentorModal);
        }
    });
    
    
    
    document.getElementById("btn-download-report").addEventListener("click", function () {

    const student = this.dataset.student;

    window.open(
        `/api/method/mentoring_system.api.download_student_report?student=${student}`
    );

});



// ==========================================
// Edit Profile Modal
// ==========================================

function loadDepartments() {

    frappe.call({
        method: "frappe.client.get_list",
        args: {
            doctype: "Department",
            fields: ["name"],
            limit_page_length: 0
        },
        callback: function(r) {

            if (r.message) {

                let select = document.getElementById("edit-department");

                select.innerHTML = '<option value="">Select Department</option>';

                r.message.forEach(function(dept) {

                    let option = document.createElement("option");
                    option.value = dept.name;
                    option.text = dept.name;

                    select.appendChild(option);

                });

            }

        }
    });

}

const editProfileBtn = document.getElementById("btn-edit-profile");
const editProfileModal = document.getElementById("edit-profile-modal");

const closeEditBtn = document.querySelector(".close-edit-modal");
const cancelEditBtn = document.querySelector(".cancel-edit-modal");

const editForm = document.getElementById("edit-profile-form");

if (editProfileBtn) {
    editProfileBtn.addEventListener("click", () => {

        loadDepartments();   // load dropdown

        editProfileModal.classList.add("active");

    });
}

if (closeEditBtn) {
    closeEditBtn.addEventListener("click", () => {
        editProfileModal.classList.remove("active");
    });
}

if (cancelEditBtn) {
    cancelEditBtn.addEventListener("click", () => {
        editProfileModal.classList.remove("active");
    });
}

// Save Profile Changes
if (editForm) {

    editForm.addEventListener("submit", function (e) {

        e.preventDefault();

        const docname = document.getElementById("student-docname").value;

        const name = document.getElementById("edit-name").value;
        const email = document.getElementById("edit-email").value;
        const department = document.getElementById("edit-department").value;
        const semester = document.getElementById("edit-semester").value;
        const phone = document.getElementById("edit-phone").value;

        fetch('/api/method/frappe.client.set_value', {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'X-Frappe-CSRF-Token': frappe.csrf_token
            },
            body: JSON.stringify({
                doctype: "Student",
                name: docname,
                fieldname: {
                    student_name: name,
                    email: email,
                    department: department,
                    semester: semester,
                    phone: phone
                }
            })
        })
        .then(res => res.json())
        .then(data => {

            if (data.message) {

                // Update UI instantly
                document.querySelector(".profile-name").textContent = name;

                document.querySelector(".profile-details-list").innerHTML = `
                    <div class="detail-item">
                        <i class="ph ph-envelope-simple"></i>
                        <span>${email}</span>
                    </div>

                    <div class="detail-item">
                        <i class="ph ph-graduation-cap"></i>
                        <span>${department}</span>
                    </div>

                    <div class="detail-item">
                        <i class="ph ph-book-open"></i>
                        <span>Semester: ${semester}</span>
                    </div>

                    <div class="detail-item">
                        <i class="ph ph-phone"></i>
                        <span>${phone}</span>
                    </div>
                `;

                editProfileModal.classList.remove("active");

                alert("Student profile updated successfully!");

            }

        })
        .catch(err => {
            console.error(err);
            alert("Error updating profile");
        });

    });

}
    
document.getElementById("searchInput").addEventListener("keyup", function() {

    let value = this.value.toLowerCase();
    let cards = document.querySelectorAll(".card");

    cards.forEach(card => {
        card.parentElement.style.display =
            card.innerText.toLowerCase().includes(value)
            ? ""
            : "none";
    });

});
});


