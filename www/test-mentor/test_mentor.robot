*** Settings ***
Library    Browser

*** Variables ***
${LIST_URL}    http://localhost:8000/mentorlist
${GRID_URL}    http://localhost:8000/mentor

*** Test Cases ***

Open Mentor List Page
    New Browser    chromium    headless=False
    New Context
    New Page    ${LIST_URL}

    Wait For Elements State    css=.student-card >> nth=0    visible
    Take Screenshot


Open Mentor Profile From List
    New Browser    chromium    headless=False
    New Context
    New Page    ${LIST_URL}

    Wait For Elements State    css=.student-card >> nth=0    visible

    Click    css=.student-card >> nth=0

    # Wait for page navigation (IMPORTANT FIX)
    Wait For Load State    networkidle

    # Fallback safe wait (page loaded)
    Wait For Elements State    css=body    visible

    Take Screenshot


Add New Mentor
    New Browser    chromium    headless=False
    New Context
    New Page    ${LIST_URL}

    Click    css=.add-btn

    Wait For Elements State    id=mentor_name    visible

    Fill Text    id=mentor_name    Test Mentor
    Fill Text    id=email    mentor@test.com
    Fill Text    id=department    Computer Science

    Click    css=button[type="submit"]

    # Wait for API + reload
    Sleep    2s

    Wait For Elements State    css=.student-card >> nth=0    visible
    Take Screenshot


Open Mentor Grid Page
    New Browser    chromium    headless=False
    New Context
    New Page    ${GRID_URL}

    Wait For Elements State    css=.mentor-card >> nth=0    visible
    Take Screenshot


Validate Mentor Grid Data
    New Browser    chromium    headless=False
    New Context
    New Page    ${GRID_URL}

    Wait For Elements State    css=.mentor-name >> nth=0    visible

    ${name}=    Get Text    css=.mentor-name >> nth=0
    Should Not Be Empty    ${name}

    ${email}=    Get Text    css=.mentor-email >> nth=0
    Should Contain    ${email}    @

    Take Screenshot


Test Mentor Modal Close
    New Browser    chromium    headless=False
    New Context
    New Page    ${LIST_URL}

    Click    css=.add-btn
    Wait For Elements State    id=mentor_name    visible

    Click    css=.close-btn

    Wait For Elements State    id=mentor_name    hidden
