"""larzdate - date arithmetic from first principles (leap years/weekdays/calendar). Zero deps."""
from larzdate.dates import (is_leap_year, days_in_month, day_of_week,
                            days_between, add_days, month_calendar, DateError)
__version__ = "0.1.0"
__all__ = ["is_leap_year", "days_in_month", "day_of_week", "days_between",
           "add_days", "month_calendar", "DateError"]
