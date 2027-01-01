from datetime import date

def calculate_retirement(birth_date: date, service_years: int, today: date | None = None):
    today = today or date.today()
    retirement_date = date(birth_date.year + service_years, birth_date.month, birth_date.day)
    remaining_days = (retirement_date - today).days
    return retirement_date, remaining_days

if __name__ == "__main__":
    y = int(input("Enter Your Birth Year: "))
    m = int(input("Enter Your Birth Month Number (1-12): "))
    d = int(input("Enter Your Birth Day (1-31): "))
    gy = int(input("Enter Government approved service duration in years: "))

    ret_date, rem_days = calculate_retirement(date(y, m, d), gy)
    print(f"\nEstimated Retirement Date: {ret_date}")
    print(f"Remaining days from today: {rem_days}")

