# Quick Start Guide - Health Prediction Web App

## 🚀 Setup in 5 Steps

### Step 1: Install Dependencies
```bash
cd c:\flutter_project\plasmagen2026\health_prediction_web
pip install -r requirements.txt
```

### Step 2: Create .env File
```bash
# Copy the example
copy .env.example .env

# Edit .env and make sure DATABASE_URL is correct:
# DATABASE_URL=postgresql://postgres:plasma123@localhost:5432/plasmagen_2026
```

### Step 3: Initialize Database
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### Step 4: Run the App
```bash
python app.py
```

### Step 5: Open in Browser
Open: **http://localhost:5000**

---

## 📋 File Structure

```
health_prediction_web/
├── app.py                      # Main Flask app
├── models.py                   # Database models (Patient)
├── forms.py                    # Form validation (PatientForm)
├── config.py                   # Configuration
├── requirements.txt            # Dependencies
├── .env.example               # Environment template
├── .gitignore                 # Git ignore rules
├── README.md                  # Full documentation
└── templates/
    ├── base.html              # Base template (navbar, footer)
    ├── index.html             # Patient list
    ├── view_patient.html      # Patient details
    ├── add_edit_patient.html  # Add/Edit form
    ├── 404.html               # Error page
    └── 500.html               # Error page
```

---

## 🎯 Features Implemented

✅ **List Patients** - See all patients with pagination
✅ **Add Patient** - Create new patient with validation
✅ **View Patient** - See detailed health metrics and prediction
✅ **Edit Patient** - Update patient information
✅ **Delete Patient** - Remove patient (with confirmation)
✅ **Health Prediction** - Automatic health risk assessment
✅ **Responsive UI** - Works on desktop, tablet, mobile
✅ **Bootstrap Styling** - Modern, professional design
✅ **Error Handling** - 404, 500 error pages
✅ **Form Validation** - Email, dates, numeric fields

---

## 🏥 Health Prediction Rules

Based on medical metrics, the app predicts:

1. **Healthy** ✅ (Green)
   - Glucose ≤ 100 AND Cholesterol ≤ 200 AND Haemoglobin ≥ 12

2. **Risk of Diabetes** ⚠️ (Orange)
   - Glucose > 140

3. **High Cholesterol Risk** ⚠️ (Orange)
   - Cholesterol > 200

4. **Low Hemoglobin** 🔴 (Red)
   - Haemoglobin < 12

---

## 📊 API Routes

| Route | Method | Description |
|-------|--------|-------------|
| / | GET | Home - List patients |
| /patient/<id> | GET | View patient |
| /add | GET/POST | Add patient |
| /edit/<id> | GET/POST | Edit patient |
| /delete/<id> | POST | Delete patient |

---

## 🐛 Troubleshooting

**Error: Database connection refused**
```
→ Make sure PostgreSQL is running
→ Check DATABASE_URL in .env
→ Verify username and password
```

**Error: ModuleNotFoundError: No module named 'flask'**
```
→ Run: pip install -r requirements.txt
```

**Error: CSRF validation failed**
```
→ Clear browser cookies and try again
→ Restart the Flask app
```

---

## 🚀 Next Steps

1. ✅ Run the app with `python app.py`
2. ✅ Visit http://localhost:5000
3. ✅ Add your first patient
4. ✅ View health predictions
5. ✅ Test all CRUD operations

---

## 💡 Tech Stack

- **Backend**: Python + Flask
- **Frontend**: HTML + Bootstrap 5
- **Database**: PostgreSQL
- **ORM**: SQLAlchemy
- **Forms**: Flask-WTF

---

**Questions? Check README.md for detailed documentation!**
