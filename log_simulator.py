import os
import random
import time

LOG_DIR = "data/logs"
os.makedirs(LOG_DIR, exist_ok=True)

log_templates = [
    "INFO: Machine running normally",
    "INFO: Routine check completed successfully",
    "WARNING: Temperature exceeded threshold",
    "WARNING: Vibration level high",
    "ERROR: Component X failed",
    "ERROR: Unexpected shutdown detected"
]

def simulate_log():
    """
    Create a new log file with random message
    """
    timestamp = int(time.time())
    log_filename = f"log_{timestamp}.txt"
    log_path = os.path.join(LOG_DIR, log_filename)

    log_content = random.choice(log_templates)

    with open(log_path, "w") as f:
        f.write(log_content)

    print(f"Simulated new log: {log_filename}")
    return log_path

# Optional: run continuously
if __name__ == "__main__":
    while True:
        simulate_log()
        time.sleep(7)