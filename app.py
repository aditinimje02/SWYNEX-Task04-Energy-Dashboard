
import json
from pathlib import Path

import pandas as pd
import streamlit as st
import plotly.express as px

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "input" / "mock-input.json"

st.set_page_config(
    page_title="Energy Monitoring Dashboard",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ Energy Monitoring Dashboard")
st.caption("Simulated energy readings and monitoring overview")

# Load supplied data
try:
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        readings = json.load(file)

    df = pd.DataFrame(readings)

    required_columns = [
        "timestamp", "sensor_id", "watts", "voltage"
    ]

    if not all(col in df.columns for col in required_columns):
        st.error("Input data is missing required columns.")
        st.stop()

    df["watts"] = pd.to_numeric(df["watts"], errors="coerce")
    df["voltage"] = pd.to_numeric(df["voltage"], errors="coerce")
    df["timestamp"] = pd.to_datetime(
        df["timestamp"], errors="coerce", utc=True
    )

    df = df.dropna(subset=required_columns)

except FileNotFoundError:
    st.error("mock-input.json not found in the input folder.")
    st.stop()
except (json.JSONDecodeError, ValueError) as error:
    st.error(f"Could not read input data: {error}")
    st.stop()

if df.empty:
    st.warning("No valid readings available.")
    st.stop()

# Demonstration thresholds
HIGH_POWER_LIMIT = 400
LOW_VOLTAGE_LIMIT = 5
HIGH_VOLTAGE_LIMIT = 11

def classify_reading(row):
    alerts = []

    if row["watts"] >= HIGH_POWER_LIMIT:
        alerts.append("HIGH POWER ALERT")

    if row["voltage"] <= LOW_VOLTAGE_LIMIT:
        alerts.append("LOW VOLTAGE ALERT")

    if row["voltage"] >= HIGH_VOLTAGE_LIMIT:
        alerts.append("HIGH VOLTAGE ALERT")

    return " | ".join(alerts) if alerts else "NORMAL"

df["alert"] = df.apply(classify_reading, axis=1)
df["status"] = df["alert"].apply(
    lambda value: "ALERT" if value != "NORMAL" else "NORMAL"
)

# Sidebar filters
st.sidebar.header("Filters")

sensors = sorted(df["sensor_id"].unique())
selected_sensors = st.sidebar.multiselect(
    "Select sensors",
    sensors,
    default=sensors
)

filtered_df = df[df["sensor_id"].isin(selected_sensors)].copy()

if filtered_df.empty:
    st.warning("Select at least one sensor to view the dashboard.")
    st.stop()

# KPI metrics
total = len(filtered_df)
average_power = filtered_df["watts"].mean()
average_voltage = filtered_df["voltage"].mean()
alert_count = (filtered_df["status"] == "ALERT").sum()

st.subheader("Energy Summary")

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Readings", total)
c2.metric("Average Power", f"{average_power:.2f} W")
c3.metric("Average Voltage", f"{average_voltage:.2f}")
c4.metric("Alert Readings", int(alert_count))

st.divider()

# Charts
st.subheader("Power Consumption Over Time")

power_chart = px.line(
    filtered_df.sort_values("timestamp"),
    x="timestamp",
    y="watts",
    color="sensor_id",
    title="Power readings (Watts)"
)
st.plotly_chart(power_chart, use_container_width=True)

left, right = st.columns(2)

with left:
    status_counts = (
        filtered_df["status"]
        .value_counts()
        .rename_axis("status")
        .reset_index(name="count")
    )

    status_chart = px.pie(
        status_counts,
        names="status",
        values="count",
        title="Normal vs Alert Readings"
    )
    st.plotly_chart(status_chart, use_container_width=True)

with right:
    voltage_chart = px.histogram(
        filtered_df,
        x="voltage",
        color="sensor_id",
        title="Voltage Distribution"
    )
    st.plotly_chart(voltage_chart, use_container_width=True)

# Detailed records
st.subheader("Reading Details")

st.dataframe(
    filtered_df[
        ["timestamp", "sensor_id", "watts", "voltage", "status", "alert"]
    ],
    use_container_width=True
)

# Download
csv_data = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    "Download Dashboard Data (CSV)",
    data=csv_data,
    file_name="energy-dashboard-data.csv",
    mime="text/csv"
)

st.caption(
    "Note: This dashboard uses supplied simulated data. "
    "Thresholds are demonstration assumptions, not safety limits."
)
