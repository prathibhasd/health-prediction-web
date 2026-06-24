# app.py - Main Flask application
from flask import Flask, render_template, request, redirect, url_for, flash
from config import Config
from models import db, Patient
from forms import PatientForm
from datetime import datetime

def create_app():
    """Application factory"""
    app = Flask(__name__)
    app.config.from_object(Config)
    
    # Initialize database
    db.init_app(app)
    
    with app.app_context():
        db.create_all()
    
    # Context processor to make datetime available in templates
    @app.context_processor
    def inject_now():
        return {'now': datetime.now}
    
    return app

app = create_app()

# ==================== ROUTES ====================

@app.route('/')
def index():
    """Home page - list all patients"""
    page = request.args.get('page', 1, type=int)
    patients = Patient.query.paginate(page=page, per_page=10)
    return render_template('index.html', patients=patients)

@app.route('/patient/<int:patient_id>')
def view_patient(patient_id):
    """View patient details"""
    patient = Patient.query.get_or_404(patient_id)
    return render_template('view_patient.html', patient=patient)

@app.route('/add', methods=['GET', 'POST'])
def add_patient():
    """Add new patient"""
    form = PatientForm()
    
    if form.validate_on_submit():
        try:
            # Check if email already exists
            existing_patient = Patient.query.filter_by(email=form.email.data).first()
            if existing_patient:
                flash('Email already registered!', 'danger')
                return redirect(url_for('add_patient'))
            
            # Create new patient
            patient = Patient(
                full_name=form.full_name.data,
                date_of_birth=form.date_of_birth.data,
                email=form.email.data,
                glucose=form.glucose.data,
                haemoglobin=form.haemoglobin.data,
                cholesterol=form.cholesterol.data
            )
            
            # Set remarks based on health prediction
            patient.remarks = patient.get_prediction()
            
            db.session.add(patient)
            db.session.commit()
            
            flash(f'Patient {patient.full_name} added successfully!', 'success')
            return redirect(url_for('index'))
        
        except Exception as e:
            db.session.rollback()
            flash(f'Error adding patient: {str(e)}', 'danger')
    
    return render_template('add_edit_patient.html', form=form, title='Add Patient')

@app.route('/edit/<int:patient_id>', methods=['GET', 'POST'])
def edit_patient(patient_id):
    """Edit patient"""
    patient = Patient.query.get_or_404(patient_id)
    form = PatientForm()
    
    if form.validate_on_submit():
        try:
            # Check if new email is unique (excluding current patient)
            existing_patient = Patient.query.filter(
                Patient.email == form.email.data,
                Patient.id != patient_id
            ).first()
            if existing_patient:
                flash('Email already registered!', 'danger')
                return redirect(url_for('edit_patient', patient_id=patient_id))
            
            # Update patient
            patient.full_name = form.full_name.data
            patient.date_of_birth = form.date_of_birth.data
            patient.email = form.email.data
            patient.glucose = form.glucose.data
            patient.haemoglobin = form.haemoglobin.data
            patient.cholesterol = form.cholesterol.data
            patient.remarks = patient.get_prediction()
            patient.updated_at = datetime.utcnow()
            
            db.session.commit()
            
            flash(f'Patient {patient.full_name} updated successfully!', 'success')
            return redirect(url_for('view_patient', patient_id=patient_id))
        
        except Exception as e:
            db.session.rollback()
            flash(f'Error updating patient: {str(e)}', 'danger')
    
    elif request.method == 'GET':
        form.full_name.data = patient.full_name
        form.date_of_birth.data = patient.date_of_birth
        form.email.data = patient.email
        form.glucose.data = patient.glucose
        form.haemoglobin.data = patient.haemoglobin
        form.cholesterol.data = patient.cholesterol
    
    return render_template('add_edit_patient.html', form=form, title='Edit Patient', patient=patient)

@app.route('/delete/<int:patient_id>', methods=['POST'])
def delete_patient(patient_id):
    """Delete patient"""
    patient = Patient.query.get_or_404(patient_id)
    patient_name = patient.full_name
    
    try:
        db.session.delete(patient)
        db.session.commit()
        flash(f'Patient {patient_name} deleted successfully!', 'success')
    except Exception as e:
        db.session.rollback()
        flash(f'Error deleting patient: {str(e)}', 'danger')
    
    return redirect(url_for('index'))

@app.errorhandler(404)
def not_found_error(error):
    """Handle 404 errors"""
    return render_template('404.html'), 404

@app.errorhandler(500)
def internal_error(error):
    """Handle 500 errors"""
    db.session.rollback()
    return render_template('500.html'), 500

if __name__ == '__main__':
    app.run(debug=True, host='localhost', port=5000)
