# SiteCast: Jobsite Weather Planner

## Overview

SiteCast is a professional desktop weather-planning tool for construction superintendents. It combines an interactive map, a seven-day hourly Open-Meteo forecast, and daily Go/Caution/No-go ratings for crane lifts, concrete pours, and roofing. It will be built in incremental stages so the layout, map, forecast, ratings, and additional planning tools are verified independently.

The course reading requires Purpose, Inputs, Calculations, Outputs, Look and feel, Validation, and Out of scope. This specification includes all seven sections, plus Platform and Features sections. Validation Results appears within Validation and remains pending until testing.

## Platform

- Language and UI: Python with the Tkinter standard-library toolkit
- Launch command: `python app.py`
- Interactive map: `tkintermapview`
- Forecast provider: free Open-Meteo API, with no API key
- Display units: Fahrenheit (`F`), miles per hour (`mph`), and local jobsite time
- Local storage: user-entered crew working hours and estimator values may remain in memory for the current run; no account or server is required
- Network behavior: show a clear loading state and an actionable error if Open-Meteo or the map tiles cannot be reached

## Purpose

SiteCast helps construction personnel identify weather-sensitive work periods for a selected jobsite. The intended user is a construction superintendent or planner comparing crane lift, concrete pour, and roofing work across the next seven days.

The app answers four practical questions:

1. Where is the jobsite?
2. What weather is forecast during scheduled work hours?
3. Is each activity rated Go, Caution, or No-go for each forecast day?
4. What are the expected weather delay hours and estimated labor cost?

All ratings are planning guidance only. They are not construction permits, safety authorization, or a substitute for crane load charts, manufacturer instructions, project specifications, concrete mix requirements, or a qualified safety review.

## Inputs

| Input | Units / range | Default | Control |
|---|---|---|---|
| Jobsite location | Latitude and longitude; valid map location | Provo, Utah (40.2338, -111.6585) when the app starts | Clickable `tkintermapview` map and optional latitude/longitude fields |
| Selected forecast day | Local jobsite date within the seven-day API result | Today | Calendar/date picker or date row |
| Crew work start | Local 24-hour time | 07:00 | Time entry or two numeric controls |
| Crew work end | Local 24-hour time | 17:00 | Time entry or two numeric controls |
| Overnight concrete curing window | Local 24-hour end time and start on following morning | 17:00 to 07:00 | Concrete settings fields |
| Crew size | Whole workers, 1-500 | 10 | Numeric spinbox/entry |
| Hourly labor cost per worker | US dollars per hour, $0-$1,000 | $35.00 | Numeric entry |
| Affected activity | Crane lifts, Concrete pours, or Roofing | Crane lifts | Dropdown |

Time validation:

- Work start must be earlier than work end. Overnight work hours are not offered in this basic working-hours control.
- Concrete curing warning uses the hours after the pour day until the next morning as a separate overnight window.
- Invalid numeric inputs remain visible and show an inline validation message; calculations are not run until corrected.

## Calculations

### Weather data

The app requests hourly `temperature_2m`, `precipitation_probability`, `wind_speed_10m`, and `wind_gusts_10m` from Open-Meteo for the selected latitude and longitude. The request uses:

- `temperature_unit=fahrenheit`
- `wind_speed_unit=mph`
- `timezone=auto`
- `forecast_days=7`

Open-Meteo may return hourly values for the local timezone. The app parses timestamps without converting away from the jobsite timezone.

A rating requires a valid value for every scheduled hour:

- Crane: valid sustained wind and gust values for every scheduled hour
- Concrete: valid temperature values for every scheduled hour
- Roofing: valid precipitation probability for every scheduled hour

Missing or malformed forecast values are not skipped in a way that creates a Go rating. The affected calendar badge displays **Insufficient data** instead of Go, Caution, or No-go. The rating detail states the missing hours and explains that a result cannot be calculated.

Open-Meteo supplies seven calendar days. The final forecast day cannot provide the following morning's curing window, so the app displays **Curing overnight forecast unavailable** for that date. Earlier pour dates display an overnight curing result only when every hourly value in the configured curing window exists and is valid.

Let:

- `T_h` = hourly temperature in F
- `W_h` = sustained wind speed in mph
- `G_h` = wind gust in mph
- `P_h` = precipitation probability as a percent
- `T_min_day` = minimum scheduled-hour temperature for the date
- `T_overnight_min` = minimum temperature in the configured overnight curing window

Scheduled hours include only timestamps on the selected date between work start and work end, inclusive of start and exclusive of end.

### Threshold rules

#### Crane lifts

These are planning thresholds, not a crane-specific wind limit:

| Rating | Sustained wind | Gust |
|---|---|---|
| Go | `W_h <= 15 mph` and `G_h <= 20 mph` | none |
| Caution | Neither No-go condition applies, and `W_h > 15 mph` or `G_h > 20 mph` | none |
| No-go | `W_h > 20 mph` or `G_h > 25 mph` | none |

The daily rating is No-go if any scheduled hour is No-go. Otherwise, it is Caution if any scheduled hour is Caution. Otherwise, it is Go.

Source distinction:

- **Published safety source:** OSHA 29 CFR 1926.1417(c) requires operations to be prohibited if a known hazard or applicable manufacturer procedure identifies a hazard in the operation or environment. The controlling crane manual and lift plan must be followed: <https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.1417>. This section does not publish a universal safe crane wind speed.
- **Assumed planning thresholds:** The 15/20 mph Go/Caution boundary and 20/25 mph Caution/No-go boundary are conservative beginner-project assumptions, not OSHA or manufacturer limits. They must be adjusted by the crane, lift plan, and actual project requirements.

#### Concrete pours

The app compares the minimum scheduled-hour temperature and any overnight low.

| Rating | Scheduled-hour minimum |
|---|---|
| Go | `T_min_day >= 50 F` |
| Caution | `40 F <= T_min_day < 50 F` |
| No-go | `T_min_day < 40 F` |

An overnight curing warning is separate from the pour rating:

- Warning if `T_overnight_min < 32 F`
- Watch if `32 F <= T_overnight_min < 40 F`
- No warning if `T_overnight_min >= 40 F`

Source distinction:

- **Published recommendation:** ACI 306R-16, *Guide to Cold Weather Concreting*, is a project-specific guide covering concrete temperature, protection, curing, and removal of protection: <https://www.concrete.org/store/productdetail.aspx?itemid=306R16>. ACI guidance requires consideration of the project, mix, and construction method; it does not establish a universal numeric cutoff for this app.
- **Assumed planning thresholds:** 50 F, 40 F, and 32 F are clearly identified app planning thresholds. They are not a substitute for the ACI guide, the mix design, supplier guidance, or project specifications.

#### Roofing

| Rating | Maximum precipitation probability during scheduled hours |
|---|---|
| Go | `P_max <= 20%` |
| Caution | `20% < P_max <= 50%` |
| No-go | `P_max > 50%` |

Source distinction:

- **Published safety source:** OSHA 29 CFR 1926.501(b)(10) requires fall protection for work on low-slope and steep roofs. Related fall-protection system and training requirements appear in 29 CFR 1926.502 and 1926.503: <https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.501>, <https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.502>, <https://www.osha.gov/laws-regs/regulations/standardnumber/1926/1926.503>. These sections do not specify a precipitation-percentage cutoff.
- **Assumed planning thresholds:** The 20% and 50% precipitation probability boundaries are app assumptions, not OSHA weather limits.

### Daily rating explanation

When the user clicks a calendar rating, the app shows:

- the rating
- the maximum scheduled sustained wind and gust for crane
- the minimum scheduled temperature and overnight temperature for concrete
- the maximum scheduled precipitation probability for roofing
- the threshold that caused the result
- whether the threshold is sourced or assumed
- data availability and any missing-hour warning

### Weather delay cost estimator

Let:

- `C` = crew size, workers
- `H` = hourly labor cost, dollars per worker-hour
- `N` = number of individual scheduled hours rated No-go for the selected affected activity, summed across the seven forecast dates, hours
- `L` = total lost worker-hours, worker-hours = `C * N`

The estimated delay cost is:

`Estimated cost = C * H * N`

Only individual hourly slots with a No-go result are counted. A No-go rating for an entire calendar day does not add every work hour; the count is exactly the number of scheduled hourly slots that meet that activity's No-go threshold. Each hourly slot is counted once. The app provides an affected-activity dropdown so estimates for crane lifts, concrete pours, and roofing are selected rather than combined.

The output displays:

- `No-go working hours`: `N`
- `Total lost worker-hours`: `L`
- `Estimated labor delay cost`: `C * H * N`

The output excludes equipment standby, subcontractor, remobilization, and productivity costs.

### Overnight concrete warning

For each pour date, the overnight window is the hours after the configured work end until the configured curing end on the next calendar date. The result is available only if every hourly value in that window exists and is valid. The final forecast day is unavailable because the seven-day API response does not include the following morning's overnight window.

## Outputs

- Initial split view: map on the left and seven-day calendar panel on the right
- Jobsite name or latitude/longitude readout
- Loading, success, partial-data, and error states
- Seven-day calendar with one colored Go/Caution/No-go badge for each of the three activities
- Color convention: green for Go, amber for Caution, red for No-go, with text labels for accessibility
- Hourly forecast table for the selected date and activity, showing local time, temperature, precipitation probability, sustained wind, and gust
- Clickable rating detail panel explaining threshold matches and forecast extrema
- Concrete overnight curing watch/warning panel
- Crew working-hours summary
- Weather delay estimator showing:
  - selected activity
  - individual No-go working hours
  - total lost worker-hours
  - crew size
  - hourly labor cost
  - estimated labor delay cost in dollars
- Download/export is not required

## Features

### Initial required features

Implement and validate these before either additional feature:

1. Interactive jobsite selection by map click
2. Seven-day hourly forecast with Fahrenheit, mph, and local time
3. Calendar ratings for crane lifts, concrete pours, and roofing
4. Clickable explanations for all ratings
5. Documented sourced and assumed thresholds

### Additional feature 1

Custom crew working hours, including overnight concrete curing warnings.

### Additional feature 2

Weather delay cost estimator using crew size, hourly labor cost, and individual forecasted No-go working hours. Display individual No-go working hours and total lost worker-hours, and use a single affected-activity selector to prevent double-counting.

At least one of these additional features is outside the course reading's example ideas: the concrete curing warning and the explicit affected-activity delay estimator add jobsite-planning decisions beyond simply entering crew hours.

## Look and feel

The app should resemble a clean construction superintendent dashboard:

- wide window, initially about 1200 by 760 pixels, with a minimum practical size of 900 by 600
- neutral light background, dark navigation text, blue primary controls, green/amber/red rating colors
- left map panel about 40% wide and right forecast/calendar panel about 60% wide
- clear section headings and large, readable controls
- no more than one main forecast panel open at a time
- rating badges include words, not only color
- status/error text uses plain language
- map marker remains visible after location selection
- controls should be usable with mouse and keyboard; fields should have labels

The desktop app does not have a required phone layout. The window should resize cleanly, preserve its major panels, and allow the user to scroll the forecast table if the window is short.

## Validation

The following three numerical cases are required before the implementation is considered validated.

### Case 1: crane hand calculation

**Exact inputs:**

- Scheduled hours: 08:00-12:00
- Hour 1: sustained wind 14 mph, gust 19 mph
- Hour 2: sustained wind 18 mph, gust 24 mph
- Hour 3: sustained wind 16 mph, gust 21 mph
- Hour 4: sustained wind 12 mph, gust 17 mph

**Expected result calculated by hand:** Hour 2 is Caution because 18 > 15 and 24 > 20 but neither 18 > 20 nor 24 > 25. Hour 3 is Caution because gust 21 > 20. The day is **Caution**.

**Source of expected result:** Independently applied to the threshold table in this specification.

### Case 2: concrete and overnight curing hand calculation

**Exact inputs:**

- Pour work hours: 07:00-11:00
- Temperatures: 43 F, 45 F, 48 F, 52 F
- Overnight curing hours: 17:00-07:00
- Overnight temperatures: 38 F, 35 F, 31 F, 34 F, 39 F

**Expected result calculated by hand:** Scheduled minimum = 43 F, so the pour rating is **Caution**. Overnight minimum = 31 F, so the curing warning is **Warning**. This matches the 40-50 F Caution range and the `<32 F` warning rule.

**Source of expected result:** Independently applied to the threshold table and ACI cold-weather guidance. The exact 40/50/32 F app limits are assumed planning thresholds.

### Case 3: roofing and delay cost

**Exact inputs:**

- Scheduled hours: 08:00-12:00
- Precipitation probabilities: 10%, 25%, 55%, 70%
- Crew size: 12
- Hourly labor cost: $45 per worker-hour
- Affected activity: Roofing

**Expected result calculated by hand:** The 10% and 25% hours are not No-go. The 55% and 70% hours are No-go because each is greater than 50%. Therefore `N = 2` individual No-go working hours, and the day is **No-go**. Total lost worker-hours = `12 * 2 = 24`; estimated labor delay cost = `12 * 45 * 2 = $1,080`.

**Source of expected result:** Independently applied to the roofing threshold table and ordinary multiplication. Probability threshold boundaries are assumed planning thresholds.

### Property check

For any fixed pair of scheduled-hour wind and gust sequences:

1. Raising any sustained wind or gust value must not improve the crane rating.
2. If all hourly precipitation probabilities are reduced but the maximum remains in the same range, the roofing rating must not become worse.
3. The delay cost must equal the selected crew size times hourly cost times No-go hours.
4. Replacing the affected activity without changing hours, crew size, or labor cost must not automatically change the cost unless the new activity has a different No-go-hour count.

This property check should be implemented with at least three small in-code or hand-calculated test cases covering each rating boundary.

### API-to-rating manual checks

For one selected location and day, testing will download raw hourly values from Open-Meteo, record the local time, temperature, precipitation probability, sustained wind, gust, and all thresholds, then manually calculate each expected rating. The app output will be compared line by line.

The forecast for the same location and period will also be compared with the National Weather Service forecast, using the location's NWS forecast page or grid-point product. The validation report will state differences but not misrepresent model differences as app errors.

### Validation Results

**Core implementation test status: partially validated.**

Actual automated results:

- **2026-12-09 feature stage:** `python3 -m unittest test_ratings.py` passed 9 tests after adding custom working-hours, overnight curing, and incomplete-data coverage tests.
- Custom work-hours parsing was verified for 7:00 AM to 5:00 PM and 24-hour whole-hour entries.
- Invalid reversed times and invalid text were verified to raise clear validation errors.
- Overnight curing tests verified Warning, Watch, Insufficient data, and final-day unavailable statuses.
- **2026-12-09:** `python3 -m unittest test_ratings.py` passed 5 tests.
- Case 1 crane hand case passed: 14/19, 18/24, 16/21, and 12/17 mph produced hourly Go, Caution, Caution, Go and a daily Caution rating.
- Case 2 concrete hand case passed: temperatures 43, 45, 48, and 52 F produced Caution, Caution, Caution, and Go hourly ratings and a daily Caution rating.
- Case 3 roofing hand case passed: probabilities 10%, 25%, 55%, and 70% produced Go, Caution, No-go, and No-go hourly ratings and a daily No-go rating.
- Missing-data property test passed: missing crane gust, concrete temperature, or roofing probability produced Insufficient data rather than Go.
- Crane property test passed for a Go sequence versus a No-go sequence.
- `python3 -m compileall -q app.py weather.py ratings.py test_ratings.py` passed.
- `python3 app.py` remained running briefly under the macOS GUI environment without startup output or an exception.
- Live Open-Meteo retrieval at Provo (40.2338, -111.6585) returned 168 hourly rows for 2026-12-09 through 2026-12-15 in America/Denver.

Actual live raw-hour comparison for 2026-12-09, 7 AM through 5 PM:

| Hour | Temp (F) | Precip (%) | Wind (mph) | Gust (mph) |
|---|---:|---:|---:|---:|
| 07:00 | 29.2 | 1 | 4.2 | 4.3 |
| 08:00 | 27.5 | 1 | 3.4 | 3.4 |
| 09:00 | 29.5 | 1 | 3.4 | 3.4 |
| 10:00 | 33.2 | 1 | 1.7 | 1.8 |
| 11:00 | 35.1 | 1 | 1.2 | 1.3 |
| 12:00 | 37.4 | 0 | 2.9 | 3.6 |
| 13:00 | 39.1 | 0 | 2.7 | 3.1 |
| 14:00 | 39.8 | 0 | 3.6 | 4.9 |
| 15:00 | 39.2 | 0 | 2.0 | 3.6 |
| 16:00 | 37.8 | 0 | 2.1 | 2.0 |

For this live day, the app logic produced Crane **Go**, Concrete **No-go** (minimum 27.5 F), and Roofing **Go** (maximum 1%). This raw comparison is an automated actual result for the same threshold code used by the app.

#### Manual displayed forecast check

**2026-12-09, Provo, Utah, 7:00 AM-5:00 PM**

Displayed values manually checked by the user:

- Maximum sustained wind: 4.2 mph
- Maximum gust: 4.9 mph
- Minimum temperature: 27.5 F
- Maximum precipitation probability: 1%

Manual application of the specification thresholds produced Crane **Go**, Concrete **No-go**, and Roofing **Go**. All three matched the ratings displayed by the app.

This is a manual check of the values shown in the app. It is not an independent Open-Meteo API verification and is not a National Weather Service comparison.

Still requiring manual verification:

- A National Weather Service comparison for Provo and the same location, period, and forecast issuance time.
- The no-network and malformed/partial-response UI branches beyond unit-level missing-data tests.

## Out of scope

- No weather authorization or permit decision
- No real-time severe-weather alarm service
- No crane load-chart calculations
- No concrete mix-temperature or curing calculations beyond the simple overnight low warning
- No mobile app or web deployment
- No account system, database, or multi-user synchronization
- No equipment-rental, remobilization, subcontractor, or indirect-cost calculations
- No exact historical-forecast verification or machine-learning forecast model
- No offline forecast data
- No labor-union wage rules or tax calculations
- No liability or safety certification

