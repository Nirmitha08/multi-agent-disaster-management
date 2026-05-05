import pandas as pd
import numpy as np

def generate_dataset(n=300):
    data = []

    for _ in range(n):
        rain = np.random.uniform(0, 20)
        temp = np.random.uniform(20, 40)
        hour = np.random.randint(0, 24)

        # Flood logic
        flood = 0.1 if rain < 2 else 0.5 if rain < 10 else 1.0

        power = 60 + temp * 2 + hour * 1.2
        water = 40 + rain * 8 + flood * 50
        emergency = 10 + flood * 100

        data.append([rain, temp, hour, power, water, emergency])

    return pd.DataFrame(data, columns=[
        "rain", "temp", "hour",
        "power", "water", "emergency"
    ])