# 🔒 Secure Coding Review

## CodeAlpha Cyber Security Internship – Task 3

### 📌 Project Overview

This project demonstrates common security vulnerabilities in Python applications and their secure alternatives.

Two applications are included:

- **vulnerable_app.py** – Demonstrates insecure coding practices.
- **secure_app.py** – Implements safer coding practices.

---

## Vulnerabilities Demonstrated

- Hardcoded Credentials
- Command Injection using `os.system()`

---

## Security Improvements

- Password input hidden using `getpass`
- Environment variables for credentials
- Restricted command execution
- `subprocess.run()` used without shell injection

---

## Tools Used

- Python 3.12
- Bandit
- VS Code

---

## Project Structure

```
CodeAlpha_SecureCodingReview
│── vulnerable_app.py
│── secure_app.py
│── requirements.txt
│── README.md
│── .gitignore
├── report
├── presentation
└── screenshots
```

---

## How to Run

```bash
pip install -r requirements.txt
python vulnerable_app.py
python secure_app.py
```

---

## Author

**Charles A**

CodeAlpha Cyber Security Internship