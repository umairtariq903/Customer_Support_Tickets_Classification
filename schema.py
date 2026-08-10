from pydantic import BaseModel, Field,EmailStr

class Ticket(BaseModel):
    ticket: str = Field(..., example="I am unable to login to my account. Please help me reset my password.")

class PredictionResponse(BaseModel):
    ticket: str = Field(..., example="I am unable to login to my account. Please help me reset my password.")
    category: str = Field(..., example="Account Issues")

class UserCreate(BaseModel):
    username: str = Field(..., example="john_doe")
    email: EmailStr = Field(..., example="john.doe@example.com")
    password: str = Field(..., example="secure_password")

class UserLogin(BaseModel):
    email: EmailStr = Field(..., example="john.doe@example.com")
    password: str = Field(..., example="secure_password")    