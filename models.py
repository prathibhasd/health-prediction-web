# models.py - Database models
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

class Patient(db.Model):
    """Patient model for storing patient health data"""
    __tablename__ = 'patients'
    
    id = db.Column(db.Integer, primary_key=True)
    full_name = db.Column(db.String(255), nullable=False)
    date_of_birth = db.Column(db.Date, nullable=False)
    email = db.Column(db.String(255), nullable=False, unique=True)
    glucose = db.Column(db.Float, nullable=False)
    haemoglobin = db.Column(db.Float, nullable=False)
    cholesterol = db.Column(db.Float, nullable=False)
    remarks = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    def __repr__(self):
        return f'<Patient {self.full_name}>'

    @staticmethod
    def predict_health(glucose, haemoglobin, cholesterol):
        """
        Predict health status based on health metrics.
        
        Args:
            glucose: Blood glucose level
            haemoglobin: Haemoglobin level
            cholesterol: Cholesterol level
        
        Returns:
            str: Health prediction result
        """
        # Check for diabetes risk
        if glucose > 140:
            return "Risk of Diabetes"
        
        # Check for high cholesterol risk
        if cholesterol > 200:
            return "High Cholesterol Risk"
        
        # Check for low hemoglobin
        if haemoglobin < 12:
            return "Low Hemoglobin"
        
        # All metrics are normal
        return "Healthy"

    def get_prediction(self):
        """Get health prediction for this patient"""
        return self.predict_health(self.glucose, self.haemoglobin, self.cholesterol)

    def get_prediction_color(self):
        """Get color code for prediction (for UI)"""
        prediction = self.get_prediction()
        colors = {
            'Healthy': 'success',
            'Risk of Diabetes': 'warning',
            'High Cholesterol Risk': 'warning',
            'Low Hemoglobin': 'danger'
        }
        return colors.get(prediction, 'info')
