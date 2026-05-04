# AI Failure Predictor
# Predicts future failures based on error history

error_history = []

def log_error(machine, error_type, duration):
    error_history.append({
        "machine": machine,
        "error": error_type,
        "duration": duration
    })

def predict_next_failure():
    if not error_history:
        print("No history yet — run longer to gather data.")
        return
    from collections import Counter
    counts = Counter(e["error"] for e in error_history)
    most_common = counts.most_common(1)[0]
    print(f"Most likely next failure: {most_common[0]} ({most_common[1]} occurrences)")

log_error("M1", "sensor_failure", 120)
log_error("M2", "low_air_pressure", 45)
log_error("M1", "sensor_failure", 90)
predict_next_failure()