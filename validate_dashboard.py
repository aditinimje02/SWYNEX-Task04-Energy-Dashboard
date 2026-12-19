
import json
import csv
from pathlib import Path

BASE_DIR = Path(__file__).parent
INPUT_FILE = BASE_DIR / "input" / "mock-input.json"
OUTPUT_FILE = BASE_DIR / "output" / "validation-results.csv"

results = []

def add_result(test_id, test_case, expected, observed, passed):
    results.append([
        test_id,
        test_case,
        expected,
        observed,
        "PASS" if passed else "FAIL",
        "Validated using supplied mock input"
    ])

# Test 1: Input file exists
exists = INPUT_FILE.exists()
add_result(
    "T01", "Input file exists",
    "File available", str(exists), exists
)

if exists:
    with open(INPUT_FILE, "r", encoding="utf-8") as file:
        readings = json.load(file)

    required = ["timestamp", "sensor_id", "watts", "voltage"]

    # Test 2: Required fields
    fields_ok = (
        isinstance(readings, list)
        and len(readings) > 0
        and all(
            isinstance(row, dict)
            and all(field in row for field in required)
            for row in readings
        )
    )

    add_result(
        "T02", "Required input fields",
        str(required), str(fields_ok), fields_ok
    )

    if fields_ok:
        watts = [float(row["watts"]) for row in readings]
        voltage = [float(row["voltage"]) for row in readings]
        sensors = set(row["sensor_id"] for row in readings)

        total = len(readings)
        average_power = sum(watts) / total
        average_voltage = sum(voltage) / total

        alert_count = 0

        for row in readings:
            w = float(row["watts"])
            v = float(row["voltage"])

            if w >= 400 or v <= 5 or v >= 11:
                alert_count += 1

        # Test 3: Total readings and sensors
        count_ok = total == 160 and len(sensors) == 8

        add_result(
            "T03", "Reading and sensor count",
            "160 readings and 8 sensors",
            f"{total} readings and {len(sensors)} sensors",
            count_ok
        )

        # Test 4: Dashboard KPI values
        kpi_ok = (
            round(average_power, 2) == 256.93
            and round(average_voltage, 2) == 7.54
        )

        add_result(
            "T04", "Average power and voltage",
            "256.93 W and 7.54",
            f"{average_power:.2f} W and {average_voltage:.2f}",
            kpi_ok
        )

        # Test 5: Alert count
        alert_ok = alert_count == 101

        add_result(
            "T05", "Alert readings count",
            "101", str(alert_count), alert_ok
        )

    else:
        for test_id, case in [
            ("T03", "Reading and sensor count"),
            ("T04", "Average power and voltage"),
            ("T05", "Alert readings count")
        ]:
            add_result(
                test_id, case, "Valid data",
                "Required fields missing", False
            )

else:
    for test_id, case in [
        ("T02", "Required input fields"),
        ("T03", "Reading and sensor count"),
        ("T04", "Average power and voltage"),
        ("T05", "Alert readings count")
    ]:
        add_result(
            test_id, case, "Valid data",
            "Input file unavailable", False
        )

OUTPUT_FILE.parent.mkdir(exist_ok=True)

with open(OUTPUT_FILE, "w", newline="", encoding="utf-8") as file:
    writer = csv.writer(file)
    writer.writerow([
        "test_id", "test_case", "expected",
        "observed", "pass_fail", "evidence"
    ])
    writer.writerows(results)

print("Dashboard validation completed!")

for result in results:
    print(result[0], ":", result[4])

print("Validation report saved to:", OUTPUT_FILE)
