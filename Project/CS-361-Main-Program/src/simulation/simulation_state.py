from .physics_engine import PhysicsEngine

class SimulationState:
    def __init__(self):
        self.objects = []
        self.physics = PhysicsEngine(gravity_y= 0.0)

    def add_object(self, obj):
        self.objects.append(obj)

    def update_all(self, dt = 1/30):
        self.physics.step(self.objects,dt)