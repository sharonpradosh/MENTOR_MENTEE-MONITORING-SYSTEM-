// Simple scripts to handle minimal interactivity
document.addEventListener('DOMContentLoaded', () => {
    // Select navigation items
    const navItems = document.querySelectorAll('.nav-item');

    // Add active state functionality
    navItems.forEach(item => {
        item.addEventListener('click', (e) => {
            // Prevent default just for demo layout links
            if (item.querySelector('a').getAttribute('href') === '#') {
                e.preventDefault();
            }

            // Ignore logout click for simple active state
            if (item.classList.contains('logout')) return;

            // Remove active class from all
            navItems.forEach(nav => nav.classList.remove('active'));

            // Add to clicked
            item.classList.add('active');
        });
    });

    // Handle dummy search input interaction
    const searchInput = document.querySelector('.search-bar input');
    if (searchInput) {
        searchInput.addEventListener('keydown', (e) => {
            if (e.key === 'Enter') {
                e.preventDefault();
                alert(`Searching for: ${searchInput.value}`);
                searchInput.value = '';
                searchInput.blur();
            }
        });
    }

    // Add Mobile Menu Toggle capabilities (For future mobile expansion)
    // In a real app we'd add a hamburger menu to the topbar for mobile
    const createMobileToggle = () => {
        const topbarActions = document.querySelector('.topbar-actions');

        // Only if mobile toggle doesn't exist
        if (topbarActions && !document.querySelector('.mobile-toggle')) {
            const toggleBtn = document.createElement('button');
            toggleBtn.className = 'icon-btn mobile-toggle';
            toggleBtn.innerHTML = '<i class="ph ph-list"></i>';
            toggleBtn.style.display = 'none'; // Hidden by CSS query media defaultly

            // basic inline style for demo
            if (window.innerWidth <= 1024) {
                toggleBtn.style.display = 'flex';
            }

            window.addEventListener('resize', () => {
                if (window.innerWidth <= 1024) {
                    toggleBtn.style.display = 'flex';
                } else {
                    toggleBtn.style.display = 'none';
                    document.querySelector('.sidebar').classList.remove('open');
                }
            });

            // Toggle sidebar
            toggleBtn.addEventListener('click', () => {
                const sidebar = document.querySelector('.sidebar');
                sidebar.classList.toggle('open');
            });

            topbarActions.prepend(toggleBtn);
        }
    };

    createMobileToggle();

    // ==========================================
    // Frappe Integration Logic
    // ==========================================

    // Configuration Setup for Frappe backend
    // IMPORTANT: Replace with your actual Frappe base URL, API Key, and Secret
    const FRAPPE_BASE_URL = 'http://localhost:8000'; // Default frappe local port
    const API_KEY = 'YOUR_API_KEY_HERE';
    const API_SECRET = 'YOUR_API_SECRET_HERE';

    // The DocType name we are interacting with in Frappe
    const DOCTYPE_NAME = 'Student Profile';

    // Helper for API headers
    const getHeaders = () => {
        return {
            'Content-Type': 'application/json',
            'Accept': 'application/json',
            'Authorization': `token ${API_KEY}:${API_SECRET}`
        };
    };

    // Modal Elements
    const addStudentBtn = document.querySelector('.primary-btn');
    const modal = document.getElementById('add-student-modal');
    const closeBtns = document.querySelectorAll('.close-modal-btn, .cancel-modal-btn');
    const addStudentForm = document.getElementById('add-student-form');
    const tableBody = document.getElementById('student-table-body');

    // 1. Modal Toggle Logic
    const openModal = () => {
        modal.classList.add('active');
        document.body.style.overflow = 'hidden'; // Prevent background scrolling
    };

    const closeModal = () => {
        modal.classList.remove('active');
        document.body.style.overflow = '';
        addStudentForm.reset();
    };

    addStudentBtn.addEventListener('click', openModal);

    closeBtns.forEach(btn => {
        btn.addEventListener('click', closeModal);
    });

    // Close on outside click
    modal.addEventListener('click', (e) => {
        if (e.target === modal) {
            closeModal();
        }
    });

    // 2. Fetch Students from Frappe
    const fetchStudents = async () => {
        try {
            // Using Frappe's REST API syntax to fetch a list of documents
            // We request specific fields to populate our table
            const fields = '["name", "student_name", "email", "roll_number", "department", "status"]';
            const url = `${FRAPPE_BASE_URL}/api/resource/${DOCTYPE_NAME}?fields=${fields}&limit_page_length=10&order_by=creation desc`;

            // If you don't have Frappe running yet, this will fail. We'll catch it and show dummy data.
            const response = await fetch(url, { headers: getHeaders() });

            if (!response.ok) {
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            const data = await response.json();
            renderTable(data.data);

        } catch (error) {
            console.error('Error fetching from Frappe:', error);
            console.log('Ensure Frappe is running locally and API keys are correct.');
            console.log('Currently displaying template dummy data.');
            // Only clear the table if it's empty to begin with, otherwise leave dummy data
        }
    };

    // 3. Render Table Rows
    const renderTable = (students) => {
        tableBody.innerHTML = ''; // Clear existing table

        if (!students || students.length === 0) {
            tableBody.innerHTML = '<tr><td colspan="5" style="text-align:center;">No students found in Frappe database.</td></tr>';
            return;
        }

        students.forEach(student => {
            // Determine status badge class
            let statusClass = 'inactive';
            if (student.status === 'Active') statusClass = 'active';
            if (student.status === 'At Risk') statusClass = 'warning';

            // Generate avatar URL
            const encodedName = encodeURIComponent(student.student_name || 'Student');
            const avatarUrl = `https://ui-avatars.com/api/?name=${encodedName}&background=random&rounded=true`;

            const tr = document.createElement('tr');
            tr.innerHTML = `
                <td>
                    <div class="student-cell">
                        <img src="${avatarUrl}" alt="${student.student_name}">
                        <div>
                            <p class="name">${student.student_name || 'N/A'}</p>
                            <p class="email">${student.email || 'N/A'}</p>
                        </div>
                    </div>
                </td>
                <td>${student.roll_number || 'N/A'}</td>
                <td>${student.department || 'N/A'}</td>
                <td><span class="status-badge ${statusClass}">${student.status || 'Unknown'}</span></td>
                <td>
                    <button class="action-btn"><i class="ph ph-dots-three"></i></button>
                </td>
            `;
            tableBody.appendChild(tr);
        });
    };

    // 4. Handle Form Submission (Add Student via Frappe)
    addStudentForm.addEventListener('submit', async (e) => {
        e.preventDefault();

        // Get button to show loading state
        const submitBtn = addStudentForm.querySelector('.submit-btn');
        const originalText = submitBtn.innerText;
        submitBtn.innerText = 'Saving...';
        submitBtn.disabled = true;

        // Gather data from form
        const formData = {
            student_name: document.getElementById('student-name').value,
            roll_number: document.getElementById('student-id').value,
            email: document.getElementById('student-email').value,
            department: document.getElementById('student-dept').value,
            status: document.getElementById('student-status').value
        };

        try {
            // Send POST request to create a new Document in Frappe
            const response = await fetch(`${FRAPPE_BASE_URL}/api/resource/${DOCTYPE_NAME}`, {
                method: 'POST',
                headers: getHeaders(),
                body: JSON.stringify(formData)
            });

            if (!response.ok) {
                const errorData = await response.json();
                console.error('Server error details:', errorData);
                throw new Error(`HTTP error! status: ${response.status}`);
            }

            // Success handling
            alert('Student added successfully to Frappe backend!');
            closeModal();

            // Re-fetch the table data to show the new entry immediately
            await fetchStudents();

        } catch (error) {
            console.error('Error saving student:', error);
            alert('Failed to connect to Frappe backend. Ensure your local server is running and CORS is configured.');
        } finally {
            submitBtn.innerText = originalText;
            submitBtn.disabled = false;
        }
    });

    // Initial fetch on page load
    fetchStudents();
});
