import time
import os

LOG_FILE = "/reading/sensor_log.txt"

print("Logger started. Waiting for sensor data...")

while not os.path.exists(LOG_FILE):
    print("[logger] waiting for sensor_log.txt to be created...")
    time.sleep(1)

with open(LOG_FILE, "r") as f:
    f.seek(0, os.SEEK_END)

    while True:
        line = f.readline()
        if line:
            print(f"[logger] new entry: {line.strip()}")
        else:
            time.sleep(1)
