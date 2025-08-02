from django.apps import AppConfig
import os
import joblib

class MypredictorConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'myPredictor'

    def ready(self):
        model_path = os.path.join(os.path.dirname(__file__), 'ml_model', 'svc.pkl')
        self.model = joblib.load(model_path)