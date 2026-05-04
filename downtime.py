# Downtime Tracker
# Tracks machine errors and accumulated downtime

machines = {
    "M1": {"status": "running", "downtime": 0, "error": None},
    "M2": {"status": "running", "downtime": 0, "error": None},
    "M3": {"status": "running", "downtime": 0, "error": None},
}

error_types = [
    "sensor_failure",
    "vision_system_error",
    "low_air_pressure",
    "electrical_issue"
]

def report_downtime():
    for machine, data in machines.items():
        print(f"{machine}: {data['status']} | Downtime: {data['downtime']}s | Error: {data['error']}")

report_downtime()