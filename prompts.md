# Prompt and Change Log

## Prompt 1

**User prompt:** "We are building a Python Tkinter desktop application called SiteCast for my CCE 270 desktop app assignment.

Before writing any application code, create an AGENTS.md file with the following instructions:

- Maintain a prompts.md file throughout development.
- Record every user prompt, what changes were made, and whether the changes worked.
- Record actual test results. Do not invent validation results.
- Follow the project specification in spec.md.
- Build the application incrementally, one feature at a time.
- Rerun the validation cases after every application change.
- Keep the code organized, readable, and appropriate for a beginner Python student.
- Wait for my approval before moving to the next development stage.
- Do not automatically commit or push changes.
Create prompts.md and record this first prompt and its outcome.

Do not build the application or create spec.md yet."

**Changes made:** No application changes were made. This prompt established the development instructions and requested creation of `AGENTS.md` and `prompts.md`.

**Outcome:** The prompt requested future setup, but that setup was not completed in the same turn. It is being completed during execution of the next prompt.

**Actual test results:** No tests were run.

## Prompt 2

**User prompt:** "Please execute my previous request now. Create AGENTS.md and prompts.md directly in the current workspace. Record both of my prompts in prompts.md. Do not write any application code yet."

**Changes made:** Created `AGENTS.md` with the development instructions and created `prompts.md` containing this prompt and the first prompt.

**Outcome:** Both files were created successfully. No application code or `spec.md` was created.

**Actual test results:** No automated tests were run because only Markdown instruction and log files were added. File creation is verified by their presence in the workspace.

## Prompt 3

**User prompt:** "Read AGENTS.md and follow its instructions.

Create spec.md for SiteCast, a construction weather planning desktop application. This is Option B, Problem 7: Jobsite Weather Planner, from the CCE 270 assignment.

Use all seven required specification sections from the course reading, plus a Platform section. The assignment is located at:
[https://byu-cce270.readthedocs.io/en/latest/unit3/05_ai_web_apps/web_hw/](https://byu-cce270.readthedocs.io/en/latest/unit3/05_ai_web_apps/web_hw/)

Platform:

- Python with Tkinter
- Launch using python app.py
- Use tkintermapview for the interactive map
- Use the free Open-Meteo API without an API key
- Use Fahrenheit, mph, and local jobsite time
Required features:

- Interactive map where the user clicks to select a jobsite.
- Seven-day hourly weather forecast.
- Calendar displaying Go, Caution, or No-go ratings for crane lifts, concrete pours, and roofing.
- Crane ratings based on sustained wind and gusts.
- Concrete ratings based on low temperatures.
- Roofing ratings based on precipitation probability.
- Clickable ratings explaining the weather conditions and thresholds that determined each rating.
- Document thresholds with reliable sources. Clearly distinguish sourced limits from assumed planning thresholds. Ratings are planning guidance, not safety authorization.
Two additional features:

1. Custom crew working hours so the activity ratings can focus on scheduled work hours. Include overnight temperature warnings for concrete curing.
2. Weather delay cost estimator using crew size, hourly labor cost per worker, and forecasted no-go working hours. Allow the user to select the affected activity to avoid double-counting costs.
Validation:

- Include at least three numerical validation cases with independently calculated expected results.
- Include at least two cases calculated by hand or from a reliable reference and one property check.
- Manually compare raw hourly forecast data against the app's ratings for one location and day.
- Compare the forecast with the National Weather Service for the same location and period.
- Include a Validation Results section, but leave actual results pending until testing is performed.
Design the app to look clean, professional, and easy for a construction superintendent to use.

Update prompts.md. Do not write application code yet. Stop after completing the specification."

**Changes made:** Created `spec.md` with the Platform section, all seven required assignment sections, an additional Features section, detailed sourced-versus-assumed thresholds, required additional features, and three numerical validation cases plus a property check. Appended this prompt to `prompts.md`.

**Outcome:** The specification and prompt log update were completed successfully. Actual validation results remain pending by design, and no application code was created.

**Actual test results:** No automated tests were run because this change added only Markdown specification and prompt-log files. File creation and content were verified by reading both files.

## Prompt 4

**User prompt:** "Review spec.md and make the following corrections before implementation:

1. Clarify that the delay cost estimator counts individual No-go working hours, not all working hours on a day rated No-go. Also display total lost worker-hours.
2. Improve the weather threshold references. Use specific, verifiable sources rather than generic publication pages. Clearly distinguish published recommendations from our assumed planning thresholds. Do not invent sources.
3. If forecast data is incomplete, display an insufficient-data warning rather than incorrectly assigning a Go rating. Address the overnight concrete curing forecast for the final forecast day.
4. Clearly separate the initial required application features from the two additional features so we can implement and validate them separately.
5. Confirm that the specification contains all seven sections required by the course reading, plus Platform and Validation Results.
6. Ensure validation case 3 calculates the two No-go hours directly from the hourly precipitation probabilities rather than treating the number of No-go hours as a separate input.
Keep everything else substantially the same. Update prompts.md with this request and the outcome. Do not write application code yet."

**Changes made:** Updated `spec.md` to count individual No-go hourly slots across the forecast, calculate and display total lost worker-hours, cite specific OSHA sections and an ACI cold-weather title, label all numeric weather cutoffs as assumed where applicable, show Insufficient data for incomplete forecast coverage, mark the final forecast-day curing window unavailable, separate initial required features from both additional features, add an explicit confirmation of the course's seven required sections, and derive both No-go hours in validation case 3 from hourly probabilities.

**Outcome:** The requested specification corrections were completed successfully. No application code was created.

**Actual test results:** No automated tests were run because only Markdown files changed. A direct read confirmed the revised sections are present and that the prompt log was updated.

## Prompt 5

**User prompt:** "Read AGENTS.md and spec.md before starting.

Build the first working version of SiteCast using Python and Tkinter.

Implement only the required core features at this stage:

- Interactive map using tkintermapview, centered on Provo, Utah.
- Allow the user to click the map to select a jobsite and place a marker.
- Retrieve a seven-day hourly forecast from Open-Meteo.
- Display temperatures in Fahrenheit, wind speeds in mph, precipitation probability in percent, and local jobsite time.
- Create a color-coded seven-day calendar with Go, Caution, and No-go ratings for crane lifts, concrete pours, and roofing.
- Make each rating clickable to display the reasoning and relevant weather values.
- Follow the weather thresholds defined in spec.md.
- Include a table displaying the raw hourly forecast.
- Handle network errors and missing forecast data without crashing or incorrectly displaying Go ratings.
- Clearly label the ratings as planning guidance, not safety authorization.
Use fixed working hours of 7 AM to 5 PM for this initial version.

Create a clean, professional interface with a map on the left and forecast information on the right. Make the window resizable.

Create app.py and any supporting Python files needed. Create requirements.txt and update README.md with installation and launch instructions.

Run available core validation cases and basic code checks. Record actual results and identify any tests that still require manual verification.

Do not implement custom working hours, overnight curing warnings, or the weather delay cost estimator yet. Those will be added in separate development stages.

Update prompts.md with this request, changes made"

**Changes made:** Created `app.py`, `weather.py`, `ratings.py`, `test_ratings.py`, and `requirements.txt`; updated `README.md`; added fixed 7 AM to 5 PM scheduled-hour logic, seven-day calendar ratings, clickable explanations, raw hourly table, missing-data handling, map selection, and network error handling. Updated `spec.md` Validation Results with actual observed test outcomes. No custom working hours, curing warnings, or delay-cost estimator were implemented.

**Outcome:** The core implementation was completed. Automated hand-case tests passed, source files compiled, dependencies installed, live Open-Meteo retrieval worked for 168 hourly rows, and a GUI startup process remained running briefly. Remaining visual, NWS comparison, and UI/network manual checks are identified as pending.

**Actual test results:** `python3 -m unittest test_ratings.py` passed 5 tests. `python3 -m compileall -q app.py weather.py ratings.py test_ratings.py` passed. Live Provo Open-Meteo retrieval returned 168 rows for America/Denver. `python3 app.py` remained running for a brief startup check. No automated visual or National Weather Service comparison was performed.

## Prompt 6

**User prompt:** "I successfully launched SiteCast on my Mac. The map and forecast data loaded correctly, but I noticed a few visual problems.

- The calendar rating buttons appear gray instead of green, amber, and red.
- The white rating text is difficult to read.
- The Concrete and Roofing row labels are cut off.
Fix these issues using macOS-compatible Tkinter widgets. Consider clickable colored labels instead of native buttons if macOS overrides button background colors. Maintain clickable rating explanations.

Also record my manual validation of the December 9, 2026, Provo forecast from 7 AM to 5 PM:

- Maximum sustained wind: 4.2 mph
- Maximum gust: 4.9 mph
- Minimum temperature: 27.5 F
- Maximum precipitation probability: 1%
I manually applied our thresholds and obtained Crane: Go, Concrete: No-go, and Roofing: Go. All three matched the displayed app ratings.

Record this as a manual check of the displayed forecast values, not an independent API or NWS comparison.

Rerun the existing automated tests and update spec.md and prompts.md. Do not add either of the additional features yet. Do not commit or push."

**Changes made:** Replaced the calendar native rating buttons with clickable Tkinter labels using macOS-stable pastel backgrounds and dark text. Preserved `<Button-1>` rating explanations. Widened and increased the minimum width of the activity-label column so Concrete and Roofing remain readable. Updated the specification with the December 9, 2026 displayed-value manual check and clearly labeled it as not an independent API or NWS comparison.

**Outcome:** The visual correction was implemented and documentation was updated. The corrected app syntax compiled, all existing unit tests passed, and the Mac-compatible GUI process started successfully for a brief launch check.

**Actual test results:** `python3 -m compileall -q app.py weather.py ratings.py test_ratings.py` passed. `python3 -m unittest test_ratings.py` passed 5 tests. `python3 app.py` remained running for a 5-second GUI startup check and was then stopped without an exception. The visual appearance requires confirmation by reopening the app on Mac, while no additional features were added.

## Prompt 7

**User prompt:** "Read AGENTS.md and spec.md.

Implement additional feature 1 only:

- Add editable crew start and end times, defaulting to 7:00 AM and 5:00 PM.
- Add an Apply Working Hours button.
- Recalculate all seven days of activity ratings using the selected working hours without downloading the forecast again.
- Validate entered times and display clear error messages for invalid entries.
- Add overnight concrete curing warnings as defined in spec.md.
- Display an unavailable warning when overnight forecast coverage is insufficient.
- Fix the calendar date headers by using abbreviated weekday and date labels, such as Wed 12/9.
Keep the interface clean, compact, and compatible with macOS.

Rerun all existing validation tests and add tests for custom working hours, overnight curing warnings, and incomplete forecast data.

Record actual validation results in spec.md and update prompts.md.

Do not implement the weather delay cost estimator yet. Do not commit or push."

**Changes made:** Added editable crew start/end fields and an Apply Working Hours control. Added work-time parsing and validation, custom scheduled-hour recalculation using cached forecast rows, weekday/date calendar headers, and a Concrete curing status row for each forecast date. Added overnight Warning/Watch/No warning/Insufficient data/final-day unavailable logic and unit tests. Updated `spec.md`, `prompts.md`, and `README.md`. The weather delay cost estimator was not implemented.

**Outcome:** The feature implementation compiled and its expanded test suite passed. A brief macOS GUI startup check remained running without an exception.

**Actual test results:** `python3 -m compileall -q app.py weather.py ratings.py test_ratings.py` passed. `python3 -m unittest test_ratings.py` passed 9 tests. A brief `python3 app.py` startup remained running for 5 seconds and was stopped. Manual confirmation of visual layout and working-hours interaction remains pending.
