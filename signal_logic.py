# signal_logic.py
import time
from config import COUNT_DURATION, MIN_RED_TIME, MAX_RED_TIME, GREEN_TIME

class TrafficSignal:
    def __init__(self):
        self.state = "RED"
        self.count_buffer = []
        self.count_start_time = None
        self.count_done = False

        self.counted_vehicles = 0
        self.red_time = 0
        self.red_start_time = None
        self.green_start_time = None

    def update(self, vehicle_count, current_time):

        if self.state == "RED":

            if self.count_start_time is None:
                self.count_start_time = current_time
                self.count_buffer = []

            if current_time - self.count_start_time <= COUNT_DURATION:
                self.count_buffer.append(vehicle_count)
            else:
                if not self.count_done:
                    self.counted_vehicles = int(
                        sum(self.count_buffer) / len(self.count_buffer)
                    )
                    self.red_time = max(
                        MIN_RED_TIME,
                        min(self.counted_vehicles * 5, MAX_RED_TIME)
                    )
                    self.red_start_time = current_time
                    self.count_done = True

            if self.count_done:
                if int(current_time - self.red_start_time) >= self.red_time:
                    self.state = "GREEN"
                    self.green_start_time = current_time

        elif self.state == "GREEN":
            if int(current_time - self.green_start_time) >= GREEN_TIME:
                self.state = "RED"
                self.count_done = False
                self.count_start_time = None

        return self.state
