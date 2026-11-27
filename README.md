# Password Strength Checker

A simple command-line Python program that checks how strong a password is, shows which security checks passed or failed, and gives suggestions to improve it.

## Technologies Used

- Python 3.8+ (standard library only, no external packages)
- Git & GitHub

## Features

- Checks minimum length (8 characters)
- Detects uppercase letters, lowercase letters, numbers, and special characters
- Shows Passed/Failed for each check
- Classifies the password as **STRONG**, **MEDIUM**, or **WEAK**
- Gives suggestions to improve a weak password
- Lets you check multiple passwords in one run

## Strength Rules

| Level  | Condition                                                          |
|--------|--------------------------------------------------------------------|
| STRONG | Length >= 8 with uppercase, lowercase, number and special character |
| MEDIUM | Length >= 8 with lowercase and number                              |
| WEAK   | Anything else                                                      |

## Setup Instructions

1. Install [Python 3](https://www.python.org/downloads/) if you don't have it.
2. Clone this repository:
   ```bash
   git clone https://github.com/smritigorai/password-strength-checker.git
   ```
3. Go to the project folder:
   ```bash
   cd password-strength-checker
   ```
4. Run the program:
   ```bash
   python password_checker.py
   ```

## Sample Output

```
===================================
      PASSWORD STRENGTH CHECKER
===================================

Enter your password: Hello@123

========== PASSWORD ANALYSIS ==========
Length: Passed
Uppercase Letter: Passed
Lowercase Letter: Passed
Number: Passed
Special Character: Passed

========== RESULT ==========
Password Strength: STRONG
```

## GitHub Repository

https://github.com/smritigorai/password-strength-checker

## Author

Smriti Gorai

Made as part of the **CodeOrbit Tech** internship program. #CodeOrbitTech #Internship
