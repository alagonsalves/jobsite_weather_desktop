import unittest

from ratings import (
    daily_concrete_rating,
    daily_crane_rating,
    daily_roofing_rating,
    hourly_concrete_rating,
    hourly_crane_rating,
    hourly_roofing_rating,
)


class RatingValidationTests(unittest.TestCase):
    def test_crane_hand_case(self):
        rows = [
            {"wind_speed": 14, "wind_gust": 19},
            {"wind_speed": 18, "wind_gust": 24},
            {"wind_speed": 16, "wind_gust": 21},
            {"wind_speed": 12, "wind_gust": 17},
        ]
        expected_hourly = ["Go", "Caution", "Caution", "Go"]
        actual_hourly = [hourly_crane_rating(row) for row in rows]
        self.assertEqual(actual_hourly, expected_hourly)
        self.assertEqual(daily_crane_rating(rows), "Caution")

    def test_concrete_hand_case(self):
        rows = [{"temperature": value} for value in (43, 45, 48, 52)]
        expected_hourly = ["Caution", "Caution", "Caution", "Go"]
        actual_hourly = [hourly_concrete_rating(row) for row in rows]
        self.assertEqual(actual_hourly, expected_hourly)
        self.assertEqual(daily_concrete_rating(rows), "Caution")

    def test_roofing_hand_case(self):
        rows = [
            {"precipitation_probability": 10},
            {"precipitation_probability": 25},
            {"precipitation_probability": 55},
            {"precipitation_probability": 70},
        ]
        actual_hourly = [hourly_roofing_rating(row) for row in rows]
        self.assertEqual(actual_hourly, ["Go", "Caution", "No-go", "No-go"])
        self.assertEqual(daily_roofing_rating(rows), "No-go")

    def test_missing_data_never_goes_to_go(self):
        crane_rows = [{"wind_speed": 10, "wind_gust": None}]
        concrete_rows = [{"temperature": None}]
        roofing_rows = [{"precipitation_probability": None}]
        self.assertEqual(daily_crane_rating(crane_rows), "Insufficient data")
        self.assertEqual(daily_concrete_rating(concrete_rows), "Insufficient data")
        self.assertEqual(daily_roofing_rating(roofing_rows), "Insufficient data")

    def test_crane_property_higher_wind_does_not_improve_rating(self):
        low = [{"wind_speed": 14, "wind_gust": 19}]
        high = [{"wind_speed": 21, "wind_gust": 26}]
        ranks = {"Go": 0, "Caution": 1, "No-go": 2, "Insufficient data": -1}
        self.assertGreaterEqual(ranks[daily_crane_rating(high)], ranks[daily_crane_rating(low)])


if __name__ == "__main__":
    unittest.main()
