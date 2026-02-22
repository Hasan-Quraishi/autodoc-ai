"""
Sample Python file for autodoc-ai testing.
Checks if a given year is a leap year.
"""
def is_leap_year(year: int) -> bool:
    """Return True if year is a leap year, else False."""
    return (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)

if __name__ == "__main__":
    for y in [2000, 2001, 2004, 2100]:
        print(f"{y}: {is_leap_year(y)}")
