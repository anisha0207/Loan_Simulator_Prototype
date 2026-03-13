def build_schedule(loan_amount, annual_interest_rate, months):
    monthly_rate = annual_interest_rate / 100 / 12

    if monthly_rate == 0:
        monthly_payment = loan_amount / months
    else:
        monthly_payment = loan_amount * (
            monthly_rate * (1 + monthly_rate) ** months
        ) / ((1 + monthly_rate) ** months - 1)

    balance = loan_amount
    schedule = []

    for month in range(1, months + 1):
        interest = balance * monthly_rate
        principal = monthly_payment - interest
        balance = balance - principal

        if balance < 0:
            balance = 0

        schedule.append({
            "month": month,
            "payment": round(monthly_payment, 2),
            "interest": round(interest, 2),
            "principal": round(principal, 2),
            "remaining_balance": round(balance, 2)
        })

    total_payment = round(monthly_payment * months, 2)
    total_interest = round(total_payment - loan_amount, 2)

    return {
        "monthly_payment": round(monthly_payment, 2),
        "total_interest": total_interest,
        "total_payment": total_payment,
        "schedule": schedule
    }