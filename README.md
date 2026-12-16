# 🛡️ PhishGuard – Phishing URL Detection System

**PhishGuard** is a web-based phishing URL detection project developed using Python, Flask, SQLite, HTML, CSS and JavaScript. It helps users identify potentially unsafe websites by analysing URLs and checking for common phishing indicators.

The project also includes educational resources to help users understand online phishing threats and improve their awareness of cybersecurity.

---

## 📌 Problem Statement

Phishing websites are designed to deceive users into visiting fake or suspicious websites. Many users find it difficult to distinguish legitimate websites from phishing links, which can expose them to online scams and data theft.

PhishGuard aims to address this problem by providing a simple URL analysis tool that highlights potential warning signs.

## 🎯 Project Objectives

- Identify potentially suspicious URLs.
- Analyse URLs using predefined phishing indicators.
- Generate a risk score based on detected warning signs.
- Help users understand common phishing techniques.
- Promote awareness about safe internet practices.

## ✨ Key Features

### 1. Phishing URL Scanner
- Accepts a URL for analysis.
- Checks for common phishing indicators.
- Generates a risk score out of 100.
- Displays a risk classification.

### 2. Risk Score Classification

| Score | Classification |
|---|---|
| 0–29 | Safe |
| 30–59 | Suspicious |
| 60–100 | Phishing |

### 3. Phishing Detection Indicators

The detection system checks for:
- URLs matching entries in a local phishing-domain list.
- IP addresses used instead of domain names.
- Presence of the `@` symbol.
- Unofficial use of brand names.
- Missing HTTPS.
- Suspicious or sensitive words in URLs.

### 4. Learning Section
Provides educational information about identifying real and fake websites.

### 5. Cybersecurity Quiz
Includes a quiz to help users test their understanding of phishing and online safety.

### 6. Safety Tips
Provides useful tips for recognising suspicious websites and practising safer browsing habits.

---

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Application logic |
| Flask | Web framework |
| SQLite | Database |
| HTML | Webpage structure |
| CSS | Styling and design |
| JavaScript | Frontend interactivity |

## 📂 Project Structure

```text
PhishGuard/
│
├── app.py
├── detector.py
├── app.js
├── quiz.js
├── index.html
├── learn.html
├── quiz.html
├── tips.html
├── style.css
├── domains.txt
├── requirements.txt
├── README.md
└── phishguard.db
```

## ⚙️ Installation and Setup

Follow these steps to run PhishGuard on your computer.

### Prerequisites

- Python 3.9 or above
- A code editor (such as VS Code)
- Git (optional)

### Step 1: Clone the Repository

```bash
git clone https://github.com/SarikaSawant-16/PhishGuard-.git
```

### Step 2: Open the Project Folder

```bash
cd PhishGuard-
```

### Step 3: Create a Virtual Environment

```bash
python -m venv venv
```

### Step 4: Activate the Virtual Environment

**Windows:**
```bash
venv\Scripts\activate
```

**macOS / Linux:**
```bash
source venv/bin/activate
```

### Step 5: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 6: Run the Application

```bash
python app.py
```

### Step 7: Open in Your Browser

Visit:

```text
http://127.0.0.1:5000/
```

---

## ⚠️ Limitations

- The detection system uses predefined rules and heuristic scoring.
- The local phishing-domain and brand lists have limited coverage.
- False positives and false negatives are possible.
- A low risk score does not guarantee that a website is safe.
- This project is developed for educational and learning purposes, not as a replacement for professional security tools.

## 🚀 Future Improvements

- Expand phishing-domain detection coverage.
- Improve URL analysis techniques.
- Enhance the detection rules.
- Improve the user interface and experience.
- Add more cybersecurity learning resources.

## 🎓 Project Purpose

PhishGuard is an educational project focused on phishing awareness, URL analysis and basic web application development.

**GitHub Repository:**  
https://github.com/SarikaSawant-16/PhishGuard-

---

*Developed as a practical project to explore Python programming, web development and cybersecurity awareness.*
