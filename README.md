# Loan Simulator Prototype

This is a small prototype for the Mifos GSoC idea: Intelligent Loan Amortisation and What-if Simulator Service.

Current features:
- FastAPI service
- POST /simulate endpoint
- fixed-rate loan amortization schedule
- returns monthly payment, total interest, total payment, and schedule

Sample input:
{
  "loan_amount": 10000,
  "annual_interest_rate": 12,
  "months": 12
}

To run:
python -m uvicorn app:app --reload