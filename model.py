from pathlib import Path
import joblib

def load_artifacts():
    global model
    model_path = Path(__file__).parent / "customer_ticket_pipeline.pkl"
    model = joblib.load(model_path)

def predict_category(ticket: str) -> str:
    prediction = model.predict([ticket])
    return prediction[0]
