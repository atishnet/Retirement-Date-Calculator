from datetime import date


def calculate_retirement(
    birth_date: date,
    service_years: int,
    today: date | None = None,
) -> tuple[date, int]:
    if service_years <= 0:
        raise ValueError("Service duration must be greater than 0 years.")

    today = today or date.today()
    target_year = birth_date.year + service_years

    # Leap-day safety: Feb 29 -> Feb 28 in non-leap target years
    try:
        retirement_date = date(target_year, birth_date.month, birth_date.day)
    except ValueError:
        retirement_date = date(target_year, 2, 28)

    remaining_days = (retirement_date - today).days
    return retirement_date, remaining_days


if __name__ == "__main__":
    dob_str = input("জন্মতারিখ লিখুন (YYYY-MM-DD): ").strip()
    gy = int(input("সরকারি অনুমোদিত চাকরির মেয়াদ (বছরে) লিখুন: ").strip())

    birth_date = date.fromisoformat(dob_str)
    ret_date, rem_days = calculate_retirement(birth_date, gy)

    print(f"\nআনুমানিক অবসরের তারিখ: {ret_date}")
    print(f"আজ থেকে বাকি দিন: {rem_days}")

