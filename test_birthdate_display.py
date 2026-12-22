import unittest
from datetime import date

from birthdate_display import calculate_age, get_weekday, is_leap_year, render_date


class BirthdateTests(unittest.TestCase):
    def test_weekday_for_leap_day(self):
        self.assertEqual(get_weekday(date(2000, 2, 29)), "вторник")

    def test_leap_year_rules(self):
        self.assertTrue(is_leap_year(2000))
        self.assertTrue(is_leap_year(2024))
        self.assertFalse(is_leap_year(1900))
        self.assertFalse(is_leap_year(2023))

    def test_age_before_birthday(self):
        birth_date = date(2000, 12, 15)
        self.assertEqual(calculate_age(birth_date, date(2026, 12, 10)), 25)

    def test_age_after_birthday(self):
        birth_date = date(2000, 2, 29)
        self.assertEqual(calculate_age(birth_date, date(2026, 12, 10)), 26)

    def test_future_date_is_rejected(self):
        with self.assertRaises(ValueError):
            calculate_age(date(2027, 1, 1), date(2026, 12, 10))

    def test_star_display_has_seven_rows(self):
        output = render_date(date(2000, 2, 29))
        self.assertEqual(len(output.splitlines()), 7)
        self.assertIn("*", output)


if __name__ == "__main__":
    unittest.main()
