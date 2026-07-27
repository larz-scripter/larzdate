"""larzdate test suite - pure stdlib unittest, zero dependencies."""
import unittest
from larzdate import (is_leap_year, days_in_month, day_of_week, days_between,
                      add_days, month_calendar, DateError)


class TestLeap(unittest.TestCase):
    def test_leap(self):
        self.assertTrue(is_leap_year(2024))
        self.assertTrue(is_leap_year(2000))
        self.assertFalse(is_leap_year(1900))   # divisible by 100 not 400
        self.assertFalse(is_leap_year(2023))

    def test_days_in_month(self):
        self.assertEqual(days_in_month(2024, 2), 29)
        self.assertEqual(days_in_month(2023, 2), 28)
        self.assertEqual(days_in_month(2024, 4), 30)
        self.assertRaises(DateError, days_in_month, 2024, 13)


class TestWeekday(unittest.TestCase):
    def test_known_weekdays(self):
        self.assertEqual(day_of_week(2024, 1, 1), "Monday")
        self.assertEqual(day_of_week(2000, 1, 1), "Saturday")
        self.assertEqual(day_of_week(2026, 7, 30), "Thursday")

    def test_bad_day(self):
        self.assertRaises(DateError, day_of_week, 2023, 2, 29)


class TestArithmetic(unittest.TestCase):
    def test_days_between(self):
        self.assertEqual(days_between((2024, 1, 1), (2024, 12, 31)), 365)  # leap
        self.assertEqual(days_between((2023, 1, 1), (2023, 1, 1)), 0)
        self.assertEqual(days_between((2024, 1, 10), (2024, 1, 1)), -9)

    def test_add_days(self):
        self.assertEqual(add_days((2024, 1, 1), 31), (2024, 2, 1))
        self.assertEqual(add_days((2024, 12, 31), 1), (2025, 1, 1))
        self.assertEqual(add_days((2025, 1, 1), -1), (2024, 12, 31))


class TestCalendar(unittest.TestCase):
    def test_calendar(self):
        cal = month_calendar(2026, 7)
        self.assertIn("Mo Tu We Th Fr Sa Su", cal)
        self.assertIn("31", cal)   # July has 31 days


if __name__ == "__main__":
    unittest.main()
