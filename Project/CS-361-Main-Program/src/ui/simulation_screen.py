from src.simulation.simulation_engine import SimulationEngine
from src.simulation.simulation_state import SimulationState
from src.objects.simple_object import SimpleObject

class SimulationScreen:
    def __init__(self):
        self.state = SimulationState()
        self.engine = SimulationEngine(self.state)
        self.next_id = 1

    def start(self):
        while True:
            print("\n=== Simulation ===")
            print("1. Add Object")
            print("2. Run Simulation")
            print("3. Pause Simulation")
            print("4. Show Objects")
            print("5. Back to Main Menu")

            choice = input("Choose an option: ")

            if choice == "1":
                self.add_object()
            elif choice == "2":
                self.engine.run()
                print("Simulation running...")
            elif choice == "3":
                self.engine.pause()
                print("Simulation paused.")
            elif choice == "4":
                self.show_objects()
            elif choice == "5":
                self.engine.pause()
                break

    def add_object(self):
        obj = SimpleObject(self.next_id)
        self.state.add_object(obj)
        print(f"Added object #{self.next_id}")
        self.next_id += 1

    def show_objects(self):
        if not self.state.objects:
            print("No objects in simulation.")
            return

        for obj in self.state.objects:
            print(f"Object {obj.id}: x={obj.x}, y={obj.y}")