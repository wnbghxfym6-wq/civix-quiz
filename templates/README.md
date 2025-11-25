# Civix – Policy Alignment Quiz (Prototype)

This is a Flask-based prototype for the Civix civic engagement project.  
It provides a clean UI, survey logic, scoring engine, and a responsive header with a dropdown hamburger menu.

---

## 🚀 Features

### ✅ Policy Survey
- 10-position questionnaire
- 1–5 scoring selection UI
- Click-based rating buttons
- Automatic answer tracking
- Dynamic scoring system comparing user input to fictional candidates

### ✅ Results Page
- Shows:
  - Best match candidate
  - Match percentage
  - Score breakdown
- Displays user-selected values

### ✅ Responsive Header + Nav
- Logo (Civix)
- Desktop stinger navigation (Home / Survey / About / Contact)
- Mobile hamburger menu with dropdown
- (Optional) Center search bar in the header

---

## 📁 Project Structure

civix_quiz/
│
├── app.py # Flask application
├── templates/
│ ├── base.html # Shared layout + header include
│ ├── header.html # Responsive navigation
│ ├── home.html
│ ├── survey.html
│ ├── results.html
│ ├── about.html
│ └── contact.html
│
└── static/
├── styles.css # Full styling for site, header, dropdown, cards
└── img/
└── civix-logo.png


---

## 🛠 Installation

### 1. Clone the repository
```bash
git clone https://github.com/<your-username>/civix-quiz.git
cd civix-quiz
