*** Settings ***
| Library | Browser |
| Suite Setup | Open The Browser |
| Suite Teardown | Close Browser |

*** Variables ***
| ${URL} | http://127.0.0.1:8000/login |

| ${STUDENT_EMAIL} | anna@gmail.com |
| ${STUDENT_PASS} | 12345 |

| ${MENTOR_EMAIL} | madhu@gmail.com |
| ${MENTOR_PASS} | 1234 |

| ${PSYCHO_EMAIL} | lintu@gmail.com |
| ${PSYCHO_PASS} | 1234 |

| ${ADMIN_EMAIL} | admin@gmail.com |
| ${ADMIN_PASS} | 1234 |

| ${WRONG_EMAIL} | wrong@gmail.com |
| ${WRONG_PASS} | wrong123 |

*** Keywords ***
Open The Browser
| New Browser | chromium | headless=False |
| New Context |
| New Page | ${URL} |

Go To Login Page
| Go To | ${URL} |
| Sleep | 2s |

Login User
| [Arguments] | ${email} | ${password} |
| Go To Login Page |
| Fill Text | #email | ${email} |
| Fill Text | #password | ${password} |
| Click | button[type="submit"] |
| Sleep | 3s |

*** Test Cases ***
Student Login
| Login User | ${STUDENT_EMAIL} | ${STUDENT_PASS} |
| Page Should Contain | Dashboard |

Mentor Login
| Login User | ${MENTOR_EMAIL} | ${MENTOR_PASS} |
| Page Should Contain | Dashboard |

Psychologist Login
| Login User | ${PSYCHO_EMAIL} | ${PSYCHO_PASS} |
| Page Should Contain | Dashboard |

Admin Login
| Login User | ${ADMIN_EMAIL} | ${ADMIN_PASS} |
| Page Should Contain | Dashboard |

Invalid Login
| Login User | ${WRONG_EMAIL} | ${WRONG_PASS} |
| Page Should Contain | Invalid |

Wrong Password
| Login User | ${STUDENT_EMAIL} | wrongpass |
| Page Should Contain | Invalid |
