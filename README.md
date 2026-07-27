# larzdate

**Date arithmetic from first principles — leap years, weekdays, days between.**

The `datetime` module hides the interesting bits. larzdate computes them out in
the open: whether a year is a leap year and why, what weekday any date falls on,
how many days lie between two dates, and a printable month calendar — all from
plain `(year, month, day)` numbers, with no dependency on `datetime`. A learning
tool that shows the algorithms. Zero dependencies.

## Install

```bash
pip install larzdate
```

## Use

```python
from larzdate import is_leap_year, day_of_week, days_between, month_calendar

is_leap_year(2024)                 # True
day_of_week(2024, 1, 1)            # 'Monday'
days_between((2024, 1, 1), (2024, 12, 31))   # 365
print(month_calendar(2026, 7))     # a printable calendar grid
```

## Learn to code with Larz

Part of the **learn-to-code toolkit** in the [Larz stack](https://github.com/larz-scripter) —
see the [Learn to Code platform](https://larzos.com/learn/). Pairs with
[larztime](https://github.com/larz-scripter/larztime).

## Tests

```bash
python -m unittest discover -s tests -v   # 7 tests
```

## License

MIT (c) larz-scripter
