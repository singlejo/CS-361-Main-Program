from .simulation_screen import SimulationScreen

class MainMenu:
    def start(self):
        print("=== Simulation Main Menu ===")
        print("1. Start Simulation")
        print("2. Exit")

        choice = input("Choose an option: ")

        if choice == "1":
            sim = SimulationScreen()
            sim.start()
        else:
            print("Goodbye!")