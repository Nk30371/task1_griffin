
import random
import json
from datetime import datetime
import os

readings = []

for i in range(300):
    distance = random.randint(2, 400)
    readings.append(distance)

print("Ultrasonic Sensor Readings:")

for i in range(0, len(readings)):
    print(f"Reading {i}: ", readings[i])

nearest = min(readings)

print("\nNearest obstacle:", nearest, "cm")

if nearest < 10:
    print("Warning! Obstacle is very close.")
    status = "proximity threshold exceeded"
else:
    print("Obstacle detected at a safe distance.")
    status = "proximity threshold intact"

data1 = {
    "nearest obstacle": nearest,
    "status": status,
    "time": str(datetime.now())
}

if os.path.exists("sensor_data.json") and os.path.getsize("sensor_data.json") > 0:
    with open("sensor_data.json", "r") as file:
        data = json.load(file)
else:
    data = []

data.append(data1)

with open("sensor_data.json", "w") as file:
    json.dump(data, file, indent=4)
