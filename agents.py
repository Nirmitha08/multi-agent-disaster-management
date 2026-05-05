import random
from datetime import datetime

class HospitalAgent:
    def __init__(self, name):
        self.name = name

        self.demand = 0
        self.allocated = 0

        self.water_demand = 0
        self.water_allocated = 0

        self.emergency_demand = 0
        self.emergency_allocated = 0

        self.critical_load = 0
        self.generator_ok = True

    def update_state(self, stage, weather):
        rain = weather["rain"]
        temp = weather["temp"]
        hour = datetime.now().hour

        flood = 0.1 if rain < 2 else 0.5 if rain < 10 else 1.0
        variation = random.randint(-10, 10)

        self.demand = int(80 + temp * 1.5 + variation)
        self.water_demand = int(50 + rain * 10 + variation)
        self.emergency_demand = int(20 + rain * 5 + variation)

        self.critical_load = int(self.demand * 0.6)
        self.generator_ok = random.random() > 0.15

    def priority_score(self):
        score = self.critical_load
        if not self.generator_ok:
            score += 100
        return score


class PowerGridAgent:
    def __init__(self):
        self.total_power = 500

    def update_supply(self, stage):
        base = 600 if stage == "LOW" else 400 if stage == "MEDIUM" else 250
        self.total_power = base + random.randint(-50, 50)

    def allocate(self, hospitals):
        logs = []

        remaining_power = self.total_power
        remaining_water = random.randint(150, 300)
        remaining_emergency = random.randint(50, 120)

        hospitals.sort(key=lambda x: x.priority_score(), reverse=True)

        for h in hospitals:
            h.allocated = min(h.demand, max(remaining_power, 0))
            remaining_power -= h.allocated

            h.water_allocated = min(h.water_demand, max(remaining_water, 0))
            remaining_water -= h.water_allocated

            h.emergency_allocated = min(h.emergency_demand, max(remaining_emergency, 0))
            remaining_emergency -= h.emergency_allocated

            logs.append(
                f"{h.name} | P:{h.allocated}/{h.demand} "
                f"W:{h.water_allocated}/{h.water_demand} "
                f"E:{h.emergency_allocated}/{h.emergency_demand}"
            )

        return logs