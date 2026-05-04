import tkinter as tk
from src.simulation.simulation_engine import SimulationEngine
from src.simulation.simulation_state import SimulationState
from src.objects.simple_object import SimpleObject

class SimulationGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Simulation Sandbox")

        # Simulation core
        self.state = SimulationState()
        self.engine = SimulationEngine(self.state)
        self.next_id = 1

        # Canvas
        self.canvas = tk.Canvas(self.root, width=600, height=400, bg="white")
        self.canvas.pack(pady=10)

        # Buttons
        btn_frame = tk.Frame(self.root)
        btn_frame.pack()

        tk.Button(btn_frame, text="New Simulation", command=self.new_sim).grid(row=0, column=0, padx=5)
        tk.Button(btn_frame, text="Add Object", command=self.add_object_popup).grid(row=0, column=1, padx=5)
        self.run_button = tk.Button(btn_frame, text="Run", command=self.engine.start)
        self.run_button.grid(row=0, column=2, padx=5)
        self.pause_button = tk.Button(btn_frame, text="Pause", command=self.engine.pause)
        self.pause_button.grid(row=0, column=3, padx=5)
        tk.Button(btn_frame, text="Edit First Object", command=lambda: self.edit_object(self.state.objects[0])).grid(row=0, column=4)

        # Start the visual update loop
        self.update_canvas()

    def new_sim(self):
        self.engine.pause()
        self.state = SimulationState()
        self.engine = SimulationEngine(self.state)
        self.next_id = 1
        self.canvas.delete("all")
        self.run_button.config(command=self.engine.start)
        self.pause_button.config(command=self.engine.pause)
        self.engine.start()

    def add_object(self):
        obj = SimpleObject(self.next_id, x=10, y=200)
        self.state.add_object(obj)
        self.next_id += 1
    
    def edit_object(self, obj):
        win = tk.Toplevel(self.root)
        win.title(f"Edit Object {obj.id}")

        tk.Label(win, text="Velocity X:").grid(row=0, column=0)
        vx_entry = tk.Entry(win)
        vx_entry.insert(0, str(obj.vx))
        vx_entry.grid(row=0, column=1)

        tk.Label(win, text="Velocity Y:").grid(row=1, column=0)
        vy_entry = tk.Entry(win)
        vy_entry.insert(0, str(obj.vy))
        vy_entry.grid(row=1, column=1)

        tk.Label(win, text="Color:").grid(row=2, column=0)
        color_entry = tk.Entry(win)
        color_entry.insert(0, obj.color)
        color_entry.grid(row=2, column=1)

        def save():
            obj.vx = float(vx_entry.get())
            obj.vy = float(vy_entry.get())
            obj.color = color_entry.get()
            win.destroy()

        tk.Button(win, text="Save", command=save).grid(row=3, column=0, columnspan=2)

    def add_object_popup(self):
        win = tk.Toplevel(self.root)
        win.title("Add Object")

        # X Position
        tk.Label(win, text="X Position:").grid(row=0, column=0)
        x_entry = tk.Entry(win)
        x_entry.insert(0, "100")
        x_entry.grid(row=0, column=1)

        # Y Position
        tk.Label(win, text="Y Position:").grid(row=1, column=0)
        y_entry = tk.Entry(win)
        y_entry.insert(0, "100")
        y_entry.grid(row=1, column=1)

        # Width
        tk.Label(win, text="Width:").grid(row=2, column=0)
        width_entry = tk.Entry(win)
        width_entry.insert(0, "20")
        width_entry.grid(row=2, column=1)

        # Height
        tk.Label(win, text="Height:").grid(row=3, column=0)
        height_entry = tk.Entry(win)
        height_entry.insert(0, "20")
        height_entry.grid(row=3, column=1)

        tk.Label(win, text="Mass(g):").grid(row=4, column=0)
        mass_entry = tk.Entry(win)
        mass_entry.insert(0, "1")
        mass_entry.grid(row=4, column=1)

        # Velocity X
        tk.Label(win, text="Velocity X:").grid(row=5, column=0)
        vx_entry = tk.Entry(win)
        vx_entry.insert(0, "1")
        vx_entry.grid(row=5, column=1)

        # Velocity Y
        tk.Label(win, text="Velocity Y:").grid(row=6, column=0)
        vy_entry = tk.Entry(win)
        vy_entry.insert(0, "0")
        vy_entry.grid(row=6, column=1)

        # Color
        tk.Label(win, text="Color:").grid(row=7, column=0)
        color_entry = tk.Entry(win)
        color_entry.insert(0, "blue")
        color_entry.grid(row=7, column=1)

        def create():
            obj = SimpleObject(
                self.next_id,
                x=int(x_entry.get()),
                y=int(y_entry.get()),
                width=int(width_entry.get()),
                height=int(height_entry.get()),
                mass = float(mass_entry.get()),
                vx=float(vx_entry.get()),
                vy=float(vy_entry.get()),
                color=color_entry.get()
        )
            self.state.add_object(obj)
            self.next_id += 1
            win.destroy()

        tk.Button(win, text="Create", command=create).grid(row=7, column=0, columnspan=2)

    def update_canvas(self):
        self.canvas.delete("all")

        for obj in self.state.objects:
            # Draw each object as a circle
            self.canvas.create_rectangle(
                obj.x, obj.y, obj.x + obj.width, obj.y + obj.height,
                fill=obj.color
            )

        # Schedule next frame
        self.root.after(30, self.update_canvas)


    def start(self):
        self.root.mainloop()