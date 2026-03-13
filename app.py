from fastapi import FastAPI
from pydantic import BaseModel, Field
from amortization import build_schedule

app = FastAPI()

class LoanInput(BaseModel):
    loan_amount: float = Field(..., gt=0)
    annual_interest_rate: float = Field(..., ge=0)
    months: int = Field(..., gt=0)

@app.get("/")
def home():
    return {"message": "loan simulator is running"}

@app.post("/simulate")
def simulate_loan(data: LoanInput):
    return build_schedule(
        loan_amount=data.loan_amount,
        annual_interest_rate=data.annual_interest_rate,
        months=data.months
    )