from .base_object import SimObject

class SimpleObject(SimObject):
    def __init__(self, object_id, x=0, y=0, width=20, height=20, vx=1, vy=0, mass = 1.0, restitution = 0.8, color="blue"):
        super().__init__(object_id, x, y)
        self.width = width
        self.height = height
        self.vx = float(vx)
        self.vy = float(vy)
        self.mass = float(mass)
        self.restitution = float(restitution)
        self.color = color
    def update(self, dt=1/30):
        self.x += self.vx
        self.y += self.vy