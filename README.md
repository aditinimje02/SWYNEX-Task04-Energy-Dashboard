
# SWYNEX Task 04 – Energy Monitoring Dashboard

## Project Overview
This project builds an interactive energy monitoring dashboard using Python and Streamlit.

It displays simulated energy readings, power consumption, voltage distribution and alert information using supplied mock data.

## Input Data
- Source: Supplied `mock-input.json`
- Total readings: 160
- Sensors: 8
- Data type: Simulated readings

## Dashboard Features
- Total readings
- Average power consumption
- Average voltage
- Alert readings count
- Power consumption over time chart
- Normal vs Alert pie chart
- Voltage distribution chart
- Sensor selection filter
- Detailed readings table
- CSV download option

## Assumptions and Decisions
- Power threshold: 400 W or above.
- Low voltage threshold: 5 or below.
- High voltage threshold: 11 or above.
- These thresholds are demonstration assumptions, not electrical safety limits.
- Only supplied mock data is used.
- Invalid or missing required values are excluded during data cleaning.

## Technologies Used
- Python
- Streamlit
- Pandas
- Plotly
- JSON and CSV

## How to Run

Install required libraries:

```bash
pip install streamlit pandas plotly
```

Start the dashboard:

```bash
streamlit run app.py
```

Run dashboard validation:

```bash
python validate_dashboard.py
```

## Validation Results

All five validation tests passed:

| Test | Result |
|---|---|
| T01 – Input file exists | PASS |
| T02 – Required input fields | PASS |
| T03 – Reading and sensor count | PASS |
| T04 – Average power and voltage | PASS |
| T05 – Alert readings count | PASS |

## Verified Dashboard Metrics

- Total readings: 160
- Average power: 256.93 W
- Average voltage: 7.54
- Alert readings: 101

## Limitations
- Dashboard uses simulated data, not live sensor readings.
- No physical energy meter is connected.
- Alerts are displayed in the dashboard; no external notifications are sent.
- Thresholds need engineering review before real-world use.
- Validation checks the supplied dataset and calculated metrics, not the performance of a live deployment.

## Conclusion
The interactive energy monitoring dashboard successfully processed 160 readings from 8 sensors. All five validation tests passed.
