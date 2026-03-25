*** Settings ***
Library    Browser
Suite Setup    Open Browser To App
Suite Teardown    Close Browser

*** Variables ***
${URL}    http://localhost:8000/psycholist

*** Keywords ***
Open Browser To App
    New Browser    chromium    headless=False
    New Context
    New Page    ${URL}
    Wait For Elements State    css=.student-card >> nth=0    visible


*** Test Cases ***

Open Psychologist List Page
    Wait For Elements State    css=.student-card >> nth=0    visible


Open Psychologist Profile From List
    Click    css=.student-card >> nth=0
    Wait For Elements State    id=page-title    visible


Add New Psychologist
    Go To    ${URL}
    Click    text=+ Add Psychologist
    Wait For Elements State    css=#psychologistModal    visible
    Wait For Elements State    id=psychologist_name    visible

    Fill Text    id=psychologist_name    Test Psycho
    Fill Text    id=email    test@psycho.com
    Fill Text    id=phone    9999999999

    Click    text=Save Psychologist
    Wait For Elements State    css=.student-card >> nth=0    visible


Open Psychologist Grid Page
    Go To    ${URL}
    Wait For Elements State    css=.student-card >> nth=0    visible


Validate Psychologist Grid Data
    ${count}=    Get Element Count    css=.student-card
    Should Be True    ${count} > 0
    Log    Found ${count} psychologists
