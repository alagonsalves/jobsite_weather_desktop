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
