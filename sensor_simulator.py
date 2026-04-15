import pandas as pd
import random
import time
import os

os.makedirs("data/sensors", exist_ok=True)

modes = ["normal", "warning", "failure"]
index = 0  # for balanced cycle


def generate_data(mode):

    if mode == "normal":
        return {
            "Air temperature [K]": [random.uniform(295, 305)],
            "Process temperature [K]": [random.uniform(305, 315)],
            "Rotational speed [rpm]": [random.randint(1200, 1600)],
            "Torque [Nm]": [random.uniform(20, 40)],
            "Tool wear [min]": [random.randint(0, 100)]
        }

    elif mode == "warning":
        return {
            "Air temperature [K]": [random.uniform(305, 320)],
            "Process temperature [K]": [random.uniform(315, 330)],
            "Rotational speed [rpm]": [random.randint(1600, 2200)],
            "Torque [Nm]": [random.uniform(40, 70)],
            "Tool wear [min]": [random.randint(100, 250)]
        }

    else:  # failure
        return {
            "Air temperature [K]": [random.uniform(320, 340)],
            "Process temperature [K]": [random.uniform(330, 360)],
            "Rotational speed [rpm]": [random.randint(2200, 3500)],
            "Torque [Nm]": [random.uniform(70, 100)],
            "Tool wear [min]": [random.randint(250, 400)]
        }


while True:

    # 🎯 BALANCED MODE (IMPORTANT)
    mode = random.choices(
    ["normal", "warning", "failure"],
    weights=[0.4, 0.3, 0.3]
)[0]
    index += 1

    data = generate_data(mode)

    df = pd.DataFrame(data)

    filename = f"data/sensors/sensor_{int(time.time())}.csv"
    df.to_csv(filename, index=False)

    print(f"{mode.upper()} data generated:", filename)

    time.sleep(5)