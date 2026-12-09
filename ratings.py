WORK_START_HOUR = 7
WORK_END_HOUR = 17


def is_valid_number(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)


def scheduled_hours(rows, date_text):
    """Return hourly rows on a local date inside 7 AM through 5 PM."""
    by_hour = {}
    for row in rows:
        timestamp = row["time"]
        if timestamp[:10] == date_text:
            hour_text = timestamp[11:13]
            if hour_text.isdigit():
                by_hour[int(hour_text)] = row

    scheduled = []
    for hour in range(WORK_START_HOUR, WORK_END_HOUR):
        if hour in by_hour:
            scheduled.append(by_hour[hour])
        else:
            scheduled.append({
                "time": "{}T{:02d}:00".format(date_text, hour),
                "temperature": None,
                "precipitation_probability": None,
                "wind_speed": None,
                "wind_gust": None,
            })
    return scheduled


def hourly_crane_rating(row):
    wind = row.get("wind_speed")
    gust = row.get("wind_gust")
    if not is_valid_number(wind) or not is_valid_number(gust):
        return "Insufficient data"
    if wind > 20 or gust > 25:
        return "No-go"
    if wind > 15 or gust > 20:
        return "Caution"
    return "Go"


def daily_crane_rating(rows):
    if not rows:
        return "Insufficient data"
    hourly = [hourly_crane_rating(row) for row in rows]
    if "Insufficient data" in hourly:
        return "Insufficient data"
    if "No-go" in hourly:
        return "No-go"
    if "Caution" in hourly:
        return "Caution"
    return "Go"


def hourly_concrete_rating(row):
    temperature = row.get("temperature")
    if not is_valid_number(temperature):
        return "Insufficient data"
    if temperature < 40:
        return "No-go"
    if temperature < 50:
        return "Caution"
    return "Go"


def daily_concrete_rating(rows):
    if not rows:
        return "Insufficient data"
    temperatures = [row.get("temperature") for row in rows]
    if any(not is_valid_number(value) for value in temperatures):
        return "Insufficient data"
    minimum = min(temperatures)
    if minimum < 40:
        return "No-go"
    if minimum < 50:
        return "Caution"
    return "Go"


def hourly_roofing_rating(row):
    probability = row.get("precipitation_probability")
    if not is_valid_number(probability):
        return "Insufficient data"
    if probability > 50:
        return "No-go"
    if probability > 20:
        return "Caution"
    return "Go"


def daily_roofing_rating(rows):
    if not rows:
        return "Insufficient data"
    probabilities = [row.get("precipitation_probability") for row in rows]
    if any(not is_valid_number(value) for value in probabilities):
        return "Insufficient data"
    maximum = max(probabilities)
    if maximum > 50:
        return "No-go"
    if maximum > 20:
        return "Caution"
    return "Go"


def crane_explanation(rows):
    if not rows:
        return "Insufficient data: no scheduled hourly forecast rows were returned."
    if any(not is_valid_number(row.get("wind_speed")) or not is_valid_number(row.get("wind_gust")) for row in rows):
        return "Insufficient data: sustained wind or gust is missing for at least one scheduled hour."
    maximum_wind = max(row["wind_speed"] for row in rows)
    maximum_gust = max(row["wind_gust"] for row in rows)
    rating = daily_crane_rating(rows)
    return (
        "Maximum scheduled sustained wind: {:.1f} mph\n"
        "Maximum scheduled gust: {:.1f} mph\n"
        "Assumed thresholds: Go <=15 mph wind and <=20 mph gust; "
        "No-go >20 mph wind or >25 mph gust; otherwise Caution.\n"
        "Result: {}.\n"
        "Planning guidance only; verify crane manufacturer limits and the lift plan."
    ).format(maximum_wind, maximum_gust, rating)


def concrete_explanation(rows):
    if not rows:
        return "Insufficient data: no scheduled hourly temperatures were returned."
    temperatures = [row.get("temperature") for row in rows]
    if any(not is_valid_number(value) for value in temperatures):
        return "Insufficient data: temperature is missing for at least one scheduled hour."
    minimum = min(temperatures)
    if minimum < 40:
        rating = "No-go"
    elif minimum < 50:
        rating = "Caution"
    else:
        rating = "Go"
    return (
        "Minimum scheduled temperature: {:.1f} F\n"
        "Assumed thresholds: Go >=50 F; Caution 40 F to <50 F; No-go <40 F.\n"
        "Result: {}.\n"
        "Planning guidance only; follow ACI 306R-16, the mix design, supplier guidance, and project specifications."
    ).format(minimum, rating)


def roofing_explanation(rows):
    if not rows:
        return "Insufficient data: no scheduled hourly precipitation probabilities were returned."
    probabilities = [row.get("precipitation_probability") for row in rows]
    if any(not is_valid_number(value) for value in probabilities):
        return "Insufficient data: precipitation probability is missing for at least one scheduled hour."
    maximum = max(probabilities)
    if maximum > 50:
        rating = "No-go"
    elif maximum > 20:
        rating = "Caution"
    else:
        rating = "Go"
    return (
        "Maximum scheduled precipitation probability: {:.0f}%\n"
        "Assumed thresholds: Go <=20%; Caution >20% and <=50%; No-go >50%.\n"
        "Result: {}.\n"
        "Planning guidance only; follow project rules and fall-protection requirements."
    ).format(maximum, rating)
