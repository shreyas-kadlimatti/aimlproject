# SmartStudy

SmartStudy is an AI-powered study planner that dynamically prioritizes scheduling and allocates daily study hours intelligently. Built with a lightweight backend logic and a modern Light UI.

## Overview
- **Priority Algorithm**: Factors in time criticality and difficulty setting. (`(10 / days_left) + difficulty`)
- **ML Focus Output**: Analyzes difficulty mapping vs historical performance utilizing a `DecisionTreeClassifier`. 
- **Modern UI**: Pure HTML, Vanilla CSS and JS integrated harmoniously with aesthetically pleasing color schemes and UI animations exactly tuned to an apple-like modern application.

## Prerequisites
Ensure you have `python` (>=3.8) set up.

## Quickstart

### How to Run (Every Time You Open the Project)

Whenever you have completely closed your terminal and the browser, just do these two steps to start everything back up:

**1. Start the Backend API Server:**
Open a new Terminal window and run:
```bash
cd /Users/shreyaskadlimatti/Desktop/eventbuddy/smartstudy/backend
source venv/bin/activate
python app.py
```
*(Leave this terminal window running in the background).*

**2. Open the Frontend UI:**
Open Finder, go to the folder `Desktop > eventbuddy > smartstudy > frontend`, and double-click the `index.html` file. It will open securely in your default browser!

---

### First-Time Installation Only 
(If you are setting this up on a brand-new computer, do this once):
```bash
cd backend
python3 -m venv venv
source venv/bin/activate
pip install -r ../requirements.txt
```

## Technologies Used
- HTML5, Vanilla JavaScript, Vanilla CSS variables.
- Flask (Python)
- Scikit-learn (ML Decision Tree Classifier built inside Model.py).
