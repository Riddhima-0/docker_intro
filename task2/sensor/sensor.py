import time
import random
import datetime

OUTPUT_FILE = "/reading/sensor_log.txt"

print("Sensor simulator started. Writing readings every 2 seconds...")

while True:
    reading = round(random.uniform(20.0, 30.0), 2)
    timestamp = datetime.datetime.now().isoformat()
    line = f"{timestamp} - Sensor reading: {reading} C\n"

    with open(OUTPUT_FILE, "a") as f:
        f.write(line)

    print(f"[sensor] wrote: {line.strip()}")
    time.sleep(2)
