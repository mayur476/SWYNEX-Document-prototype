import csv
from pathlib import Path

# SENSOR VALIDATION
def validate_sensor(sensor):
    sensors = ["temperature", "voltage", "current"]
    return sensor in sensors


# MISSING DATA VALIDATION
def validate_data(sensor, value, threshold):
    if sensor == "" or value == "" or threshold == "":
        return False
    return True


# NUMERIC VALIDATION
def validate_numeric(value, threshold):
    try:
        int(value)
        int(threshold)
        return True
    except (ValueError, TypeError):
        return False


# THRESHOLD CHECKING
def check_threshold(value, threshold):
    if value > threshold:
        return "Above Threshold"
    return "Not Above Threshold"


# TASK 4 TEST CASES
test_cases = [
    {
        "test_id": "T01",
        "test_case": "Normal input",
        "sensor": "voltage",
        "value": "42",
        "threshold": "60",
        "expected": "VALID RECORD - Not Above Threshold"
    },
    {
        "test_id": "T02",
        "test_case": "Missing or empty input",
        "sensor": "voltage",
        "value": "",
        "threshold": "60",
        "expected": "INVALID RECORD - Missing Data"
    },
    {
        "test_id": "T03",
        "test_case": "Constraint violation",
        "sensor": "humidity",
        "value": "50",
        "threshold": "60",
        "expected": "INVALID RECORD - Invalid Sensor"
    }
]


# RUN VALIDATION TESTS
results = []

print("========== TASK 4 VALIDATION ==========")

for test in test_cases:

    sensor = test["sensor"]
    value = test["value"]
    threshold = test["threshold"]

    if not validate_sensor(sensor):
        observed = "INVALID RECORD - Invalid Sensor"

    elif not validate_data(sensor, value, threshold):
        observed = "INVALID RECORD - Missing Data"

    elif not validate_numeric(value, threshold):
        observed = "INVALID RECORD - Invalid Numeric Data"

    else:
        result = check_threshold(int(value), int(threshold))
        observed = "VALID RECORD - " + result

    pass_fail = "PASS" if observed == test["expected"] else "FAIL"

    results.append({
        "test_id": test["test_id"],
        "test_case": test["test_case"],
        "expected": test["expected"],
        "observed": observed,
        "pass_fail": pass_fail,
        "evidence": "Console output"
    })

    print("\nTest ID:", test["test_id"])
    print("Test Case:", test["test_case"])
    print("Expected:", test["expected"])
    print("Observed:", observed)
    print("Result:", pass_fail)


# SAVE RESULTS
output_path = Path(__file__).resolve().parent / "task04-validation-results.csv"

with open(output_path, "w", newline="") as file:
    fieldnames = [
        "test_id",
        "test_case",
        "expected",
        "observed",
        "pass_fail",
        "evidence"
    ]

    writer = csv.DictWriter(file, fieldnames=fieldnames)
    writer.writeheader()
    writer.writerows(results)

print("\nValidation completed!")
print("Results saved:", output_path)
