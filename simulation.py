from agents import HospitalAgent, PowerGridAgent
from data_fetch import get_weather

class Simulation:
    def __init__(self):
        self.grid = PowerGridAgent()
        self.hospitals = [
            HospitalAgent("Hospital A"),
            HospitalAgent("Hospital B"),
            HospitalAgent("Hospital C"),
        ]

    def step(self, stage):
        weather = get_weather()

        for h in self.hospitals:
            h.update_state(stage, weather)

        self.grid.update_supply(stage)
        logs = self.grid.allocate(self.hospitals)

        return self.hospitals, self.grid.total_power, logs, weather