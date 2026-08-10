from fastapi import FastAPI
from model import load_artifacts,predict_category
from schema import Ticket, PredictionResponse
from database import engine, SessionLocal
from db_models import Base
from fastapi import Depends
from database import get_db
from sqlalchemy.orm import Session
from db_models import Prediction, User
from auth import router as auth_router
from auth import get_current_user
from redis_client import redis_client
import hashlib
import json

Base.metadata.create_all(bind=engine)

app = FastAPI(title="customer support tickets classification", description="customer support API", version="1.0.0")
app.include_router(auth_router)

@app.on_event("startup")
def startup_event():
    load_artifacts()

@app.get("/")
def root():
    return {"message": "Welcome to the customer support tickets classification API!"}


@app.post("/predict")
def predict_category_endpoint(
    ticket: Ticket,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    # Create Redis cache key
    ticket_hash = hashlib.sha256(
        ticket.ticket.encode()
    ).hexdigest()

    cache_key = f"prediction:{ticket_hash}"

    # Check Redis first
    cached_prediction = redis_client.get(cache_key)

    if cached_prediction:
        return json.loads(cached_prediction)

    # Cache miss → run ML model
    category = predict_category(ticket.ticket)

    confidence = 0.95  # Placeholder for now

    # Save prediction in PostgreSQL
    prediction = Prediction(
        text=ticket.ticket,
        predicted_category=category,
        confidence=confidence,
        user_id=current_user.id
    )

    db.add(prediction)
    db.commit()
    db.refresh(prediction)

    # Prepare response
    result = {
        "ticket": ticket.ticket,
        "category": category,
        "confidence": confidence
    }

    # Save prediction in Redis for 1 hour
    redis_client.set(
        cache_key,
        json.dumps(result),
        ex=3600
    )

    return result

@app.get("/predictions")
def get_predictions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    predictions = (
        db.query(Prediction)
        .filter(Prediction.user_id == current_user.id)
        .all()
    )

    return predictions    
