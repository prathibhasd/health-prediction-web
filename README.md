# Health Prediction Web App

A **Python Flask-based health prediction web application** for managing patient health records and predicting health risks based on medical metrics.

## 🎯 Features

✅ **Patient Management**
- Create, read, update, and delete patient records
- Store patient personal information and health metrics
- Email validation and duplicate prevention

✅ **Health Prediction**
- Automatic health status prediction based on:
  - Blood Glucose levels
  - Haemoglobin levels
  - Cholesterol levels
- Color-coded risk levels (Healthy, Warning, Critical)

✅ **Beautiful UI**
- Responsive Bootstrap 5 design
- Modern gradient backgrounds
- Intuitive user interface
- Mobile-friendly

✅ **Data Management**
- Pagination for large patient lists
- Advanced search and filtering
- Detailed patient view with health metrics
- Audit timestamps (created/updated)

## 🛠️ Tech Stack

**Backend:**
- Python 3.8+
- Flask 3.0.0
- Flask-SQLAlchemy (ORM)
- Flask-WTF (Forms)
- Pydantic/WTForms (Validation)

**Frontend:**
- HTML5
- CSS3
- Bootstrap 5
- Font Awesome (Icons)

**Database:**
- PostgreSQL
- SQLAlchemy ORM

## 📋 Prerequisites

- Python 3.8 or higher
- PostgreSQL database
- pip (Python package manager)

## 🚀 Quick Start

### 1. Clone or Download the Project
```bash
cd health_prediction_web
```

### 2. Create Virtual Environment
```bash
# On Windows
python -m venv venv
venv\Scripts\activate

# On macOS/Linux
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables
```bash
# Copy the example file
copy .env.example .env

# Edit .env with your database credentials
# DATABASE_URL=postgresql://postgres:YOUR_PASSWORD@localhost:5432/plasmagen_2026
```

### 5. Initialize Database
```bash
python
>>> from app import app, db
>>> with app.app_context():
...     db.create_all()
>>> exit()
```

### 6. Run the Application
```bash
python app.py
```

The app will run at: **http://localhost:5000**

## 📁 Project Structure

```
health_prediction_web/
├── app.py                 # Main Flask application
├── models.py              # Database models
├── forms.py               # WTForms validation forms
├── config.py              # Configuration settings
├── requirements.txt       # Python dependencies
├── .env.example           # Environment variables template
├── templates/
│   ├── base.html          # Base template with navbar/footer
│   ├── index.html         # Patient list page
│   ├── view_patient.html  # Patient details page
│   ├── add_edit_patient.html  # Add/Edit form
│   ├── 404.html           # 404 error page
│   └── 500.html           # 500 error page
└── README.md              # This file
```

## 🗄️ Database Schema

### Patients Table
```sql
CREATE TABLE patients (
    id SERIAL PRIMARY KEY,
    full_name VARCHAR(255) NOT NULL,
    date_of_birth DATE NOT NULL,
    email VARCHAR(255) UNIQUE NOT NULL,
    glucose FLOAT NOT NULL,
    haemoglobin FLOAT NOT NULL,
    cholesterol FLOAT NOT NULL,
    remarks VARCHAR(255),
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

## 🏥 Health Prediction Logic

The app predicts health status based on these rules:

| Condition | Glucose > 140 | Cholesterol > 200 | Haemoglobin < 12 | Prediction |
|-----------|---|---|---|---|
| ✓ | ✗ | ✗ | ✗ | Risk of Diabetes |
| ✗ | ✓ | ✗ | ✗ | High Cholesterol Risk |
| ✗ | ✗ | ✓ | ✗ | Low Hemoglobin |
| ✗ | ✗ | ✗ | ✓ | Healthy |

## 📝 API Endpoints (Routes)

| Route | Method | Description |
|-------|--------|-------------|
| `/` | GET | Home page - List all patients |
| `/patient/<id>` | GET | View patient details |
| `/add` | GET, POST | Add new patient |
| `/edit/<id>` | GET, POST | Edit patient |
| `/delete/<id>` | POST | Delete patient |

## 🔒 Validation Rules

**Personal Information:**
- Full Name: Required, 1-255 characters
- Date of Birth: Required, cannot be in the future
- Email: Required, valid email format, unique

**Health Metrics:**
- Glucose: Required, positive number (normal: 70-100 mg/dL)
- Haemoglobin: Required, positive number (normal: 12-17.5 g/dL)
- Cholesterol: Required, positive number (normal: <200 mg/dL)

## 🎨 UI Features

- **Responsive Design**: Works on desktop, tablet, and mobile
- **Color-Coded Health Status**:
  - 🟢 Green (Healthy)
  - 🟡 Yellow (Warning/Risk)
  - 🔴 Red (Critical)
- **Bootstrap 5 Components**:
  - Modern cards and tables
  - Modals for confirmations
  - Flash messages for feedback
  - Pagination for large datasets

## 🔧 Configuration

Edit `config.py` or `.env` to customize:

```python
# Database
DATABASE_URL = 'postgresql://user:password@localhost:5432/dbname'

# Flask
SECRET_KEY = 'your-secret-key'
FLASK_ENV = 'development'
DEBUG = True
```

## 📊 Example Usage

1. **Add Patient**
   - Click "Add New Patient"
   - Fill in personal and health information
   - Click "Submit"

2. **View Patient Details**
   - Click "View" on any patient
   - See health prediction and metrics
   - View creation/update timestamps

3. **Edit Patient**
   - Click "Edit" on any patient
   - Modify information
   - Click "Submit"

4. **Delete Patient**
   - Click "Delete" on any patient
   - Confirm deletion

## 🐛 Troubleshooting

**Database Connection Error**
```
Check your DATABASE_URL in .env
Ensure PostgreSQL is running
Verify credentials are correct
```

**ModuleNotFoundError**
```bash
# Reinstall dependencies
pip install -r requirements.txt
```

**Port Already in Use**
```python
# In app.py, change port:
app.run(debug=True, host='localhost', port=5001)
```

## 🚀 Deployment

To deploy to production:

1. Set `FLASK_ENV=production`
2. Change `SECRET_KEY` to a strong value
3. Use a production WSGI server (Gunicorn):
   ```bash
   pip install gunicorn
   gunicorn -w 4 -b 0.0.0.0:5000 app:app
   ```
4. Use a reverse proxy (Nginx)
5. Enable HTTPS/SSL

## 📚 Additional Resources

- [Flask Documentation](https://flask.palletsprojects.com/)
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [Bootstrap 5 Documentation](https://getbootstrap.com/docs/5.0/)
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)

## 📄 License

This project is open source and available under the MIT License.

---

**Built with ❤️ using Python & Flask**
