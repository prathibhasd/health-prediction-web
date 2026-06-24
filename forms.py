# forms.py - Flask-WTF forms
from flask_wtf import FlaskForm
from wtforms import StringField, FloatField, SubmitField
from wtforms.fields import DateField
from wtforms.validators import DataRequired, Email, NumberRange, ValidationError
from datetime import datetime

class PatientForm(FlaskForm):
    """Form for adding/editing patients"""
    
    full_name = StringField(
        'Full Name',
        validators=[DataRequired(message='Full name is required')],
        render_kw={'class': 'form-control', 'placeholder': 'Enter full name'}
    )
    
    date_of_birth = DateField(
        'Date of Birth',
        validators=[DataRequired(message='Date of birth is required')],
        render_kw={'class': 'form-control'}
    )
    
    email = StringField(
        'Email',
        validators=[
            DataRequired(message='Email is required'),
            Email(message='Please enter a valid email address')
        ],
        render_kw={'class': 'form-control', 'placeholder': 'Enter email address'}
    )
    
    glucose = FloatField(
        'Glucose Level',
        validators=[
            DataRequired(message='Glucose level is required'),
            NumberRange(min=0, message='Glucose must be a positive number')
        ],
        render_kw={'class': 'form-control', 'placeholder': 'Enter glucose level', 'step': '0.1'}
    )
    
    haemoglobin = FloatField(
        'Haemoglobin Level',
        validators=[
            DataRequired(message='Haemoglobin level is required'),
            NumberRange(min=0, message='Haemoglobin must be a positive number')
        ],
        render_kw={'class': 'form-control', 'placeholder': 'Enter haemoglobin level', 'step': '0.1'}
    )
    
    cholesterol = FloatField(
        'Cholesterol Level',
        validators=[
            DataRequired(message='Cholesterol level is required'),
            NumberRange(min=0, message='Cholesterol must be a positive number')
        ],
        render_kw={'class': 'form-control', 'placeholder': 'Enter cholesterol level', 'step': '0.1'}
    )
    
    submit = SubmitField('Submit', render_kw={'class': 'btn btn-primary'})

    def validate_date_of_birth(self, field):
        """Validate that date of birth is not in the future"""
        if field.data > datetime.now().date():
            raise ValidationError('Date of birth cannot be in the future.')
