import time
import threading

class SimulationEngine:
    def __init__(self, state):
        self.state = state
        self.running = False
        self._thread = None
        self.dt = 1/30

    def _loop(self):
        while self.running:
            self.state.update_all(self.dt)
            time.sleep(self.dt)  # timestep

    def start(self):
        if not self.running:
            self.running = True
            self._thread = threading.Thread(target=self._loop, daemon=True)
            self._thread.start()

    def pause(self):
        self.running = False