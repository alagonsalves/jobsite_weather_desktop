import unittest

from ratings import (
    daily_concrete_rating,
    daily_crane_rating,
    daily_roofing_rating,
    hourly_concrete_rating,
    hourly_crane_rating,
    hourly_roofing_rating,
    overnight_curing_status,
    scheduled_hours,
    validate_work_hours,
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

    def test_custom_work_hours_schedule_and_change_ratings(self):
        rows = [
            {"time": "2026-12-09T06:00", "wind_speed": 30, "wind_gust": 35,
             "temperature": 35, "precipitation_probability": 80},
            {"time": "2026-12-09T09:00", "wind_speed": 5, "wind_gust": 8,
             "temperature": 55, "precipitation_probability": 10},
        ]
        morning_only = scheduled_hours(rows, "2026-12-09", 6, 8)
        office_hours = scheduled_hours(rows, "2026-12-09", 8, 10)
        self.assertEqual(len(morning_only), 2)
        self.assertEqual(daily_crane_rating(morning_only), "Insufficient data")
        self.assertEqual(daily_crane_rating(office_hours), "Insufficient data")
        self.assertEqual(daily_crane_rating(scheduled_hours(
            [{"time": "2026-12-09T09:00", "wind_speed": 30, "wind_gust": 35,
              "temperature": 55, "precipitation_probability": 10}],
            "2026-12-09", 9, 10,
        )), "No-go")

    def test_work_time_validation_accepts_and_rejects(self):
        self.assertEqual(validate_work_hours("7:00 AM", "5:00 PM"), (7, 17))
        self.assertEqual(validate_work_hours("08:00", "16:00"), (8, 16))
        with self.assertRaises(ValueError):
            validate_work_hours("5:00 PM", "7:00 AM")
        with self.assertRaises(ValueError):
            validate_work_hours("coffee", "5:00 PM")

    def test_overnight_curing_warning_watch_and_unavailable(self):
        warning_rows = []
        for hour in range(18, 24):
            warning_rows.append({
                "time": "2026-12-09T{:02d}:00".format(hour),
                "temperature": 38 if hour < 21 else 31,
            })
        for hour in range(0, 7):
            warning_rows.append({
                "time": "2026-12-10T{:02d}:00".format(hour),
                "temperature": 35 if hour < 4 else 34,
            })
        self.assertEqual(overnight_curing_status(warning_rows, "2026-12-09", 17), "Warning")

        watch_rows = []
        for hour in range(18, 24):
            watch_rows.append({
                "time": "2026-12-09T{:02d}:00".format(hour),
                "temperature": 39,
            })
        for hour in range(0, 7):
            watch_rows.append({
                "time": "2026-12-10T{:02d}:00".format(hour),
                "temperature": 35,
            })
        self.assertEqual(overnight_curing_status(watch_rows, "2026-12-09", 17), "Watch")

        final_day = [
            {"time": "2026-12-10T07:00", "temperature": 35},
        ]
        self.assertEqual(
            overnight_curing_status(final_day, "2026-12-10", 17),
            "Curing overnight forecast unavailable",
        )

    def test_overnight_curing_missing_hour_is_insufficient_data(self):
        rows = [
            {"time": "2026-12-09T18:00", "temperature": 38},
            {"time": "2026-12-10T06:00", "temperature": 34},
        ]
        self.assertEqual(
            overnight_curing_status(rows, "2026-12-09", 17),
            "Insufficient data",
        )


if __name__ == "__main__":
    unittest.main()
