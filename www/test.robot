*** Settings ***
Library    Browser

*** Variables ***
${URL}    http://localhost:8000/studentlist

*** Test Cases ***
Open Student List Page
    New Browser    chromium    headless=False
    New Context
    New Page    ${URL}

   Wait For Elements State    css=.student-card >> nth=0    visible
    Take Screenshot
    
Open Student Profile
    New Browser    chromium    headless=False
    New Context
    New Page    ${URL}

    Wait For Elements State    css=.student-card >> nth=0    visible

    Click    css=.student-card >> nth=0

    Wait For Elements State    css=.profile-name    visible

    Get Text    css=.profile-name
    Take Screenshot
   
Add New Student
    New Browser    chromium    headless=False
    New Context
    New Page    ${URL}

    Click    text=+ Add Student

    Wait For Elements State    id=student_name    visible

    Fill Text    id=student_name    Test Student
    Fill Text    id=email    test@test.com
    Fill Text    id=department    Computer Science
    Fill Text    id=semester    3

    Click    css=button[type="submit"]

    Sleep    2s
    Take Screenshot
