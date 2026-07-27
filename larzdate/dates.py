# -*- coding: utf-8 -*-
"""Date arithmetic from first principles - leap years, weekdays, days between.

The datetime module hides the interesting bits. larzdate computes them out in the
open: whether a year is a leap year and why, what weekday any date falls on, how
many days lie between two dates, and a printable month calendar - all from plain
(year, month, day) numbers, with no dependency on datetime. A learning tool that
shows the algorithms instead of hiding them. Zero dependencies.

    from larzdate import is_leap_year, day_of_week, days_between, month_calendar

    is_leap_year(2024)                 # True
    day_of_week(2024, 1, 1)            # 'Monday'
    days_between((2024, 1, 1), (2024, 12, 31))   # 365
    print(month_calendar(2026, 7))     # a printable calendar grid
"""

__all__ = ["is_leap_year", "days_in_month", "day_of_week", "days_between",
           "add_days", "month_calendar", "DateError"]

_WEEKDAYS = ["Monday", "Tuesday", "Wednesday", "Thursday",
             "Friday", "Saturday", "Sunday"]
_MONTH_DAYS = [31, 28, 31, 30, 31, 30, 31, 31, 30, 31, 30, 31]


class DateError(ValueError):
    """An invalid date (bad month, day out of range, etc.)."""


def is_leap_year(year):
    """True if ``year`` is a leap year (divisible by 4, but not 100 unless 400)."""
    y = int(year)
    return y % 4 == 0 and (y % 100 != 0 or y % 400 == 0)


def days_in_month(year, month):
    """How many days are in a given month, accounting for leap years."""
    month = int(month)
    if not 1 <= month <= 12:
        raise DateError("month must be 1-12, got %r" % month)
    if month == 2 and is_leap_year(year):
        return 29
    return _MONTH_DAYS[month - 1]


def _validate(year, month, day):
    dim = days_in_month(year, month)
    if not 1 <= int(day) <= dim:
        raise DateError("day %r is out of range for %04d-%02d (1-%d)"
                        % (day, int(year), int(month), dim))


def _days_before_year(year):
    y = int(year) - 1
    return y * 365 + y // 4 - y // 100 + y // 400


def _ordinal(year, month, day):
    """Day number since 0001-01-01 (which is day 1) - proleptic Gregorian."""
    _validate(year, month, day)
    total = _days_before_year(year)
    for m in range(1, int(month)):
        total += days_in_month(year, m)
    return total + int(day)


def _from_ordinal(n):
    year = 1
    while _days_before_year(year + 1) < n:
        year += 1
    while _days_before_year(year) >= n:
        year -= 1
    rem = n - _days_before_year(year)
    month = 1
    while rem > days_in_month(year, month):
        rem -= days_in_month(year, month)
        month += 1
    return (year, month, rem)


def day_of_week(year, month, day):
    """The weekday name a date falls on (e.g. 'Monday')."""
    # 0001-01-01 is a Monday in the proleptic Gregorian calendar.
    return _WEEKDAYS[(_ordinal(year, month, day) - 1) % 7]


def days_between(date1, date2):
    """The number of days from ``date1`` to ``date2`` (each a (y, m, d) tuple).
    Positive if date2 is later; negative if earlier."""
    return _ordinal(*date2) - _ordinal(*date1)


def add_days(date, n):
    """Return the (y, m, d) that is ``n`` days after ``date`` (n may be negative)."""
    return _from_ordinal(_ordinal(*date) + int(n))


def month_calendar(year, month):
    """A printable month calendar (Monday-first), like the unix ``cal`` command."""
    start = _WEEKDAYS.index(day_of_week(year, month, 1))   # 0 = Monday
    total = days_in_month(year, month)
    lines = ["Mo Tu We Th Fr Sa Su"]
    row = ["  "] * start
    for d in range(1, total + 1):
        row.append("%2d" % d)
        if len(row) == 7:
            lines.append(" ".join(row))
            row = []
    if row:
        lines.append(" ".join(row))
    return "\n".join(lines)
