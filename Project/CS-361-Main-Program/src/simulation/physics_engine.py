import math

class PhysicsEngine:
    def __init__(self, gravity_y=0.0):
        self.gravity_y = gravity_y
        # friction coefficients (tweak as you like)
        self.static_friction = 0.4
        self.dynamic_friction = 0.2

    # ---------- PUBLIC STEP ----------

    def step(self, objects, dt):
        # 1. Apply gravity
        self.apply_gravity(objects, dt)

        # 2. Integrate positions
        for obj in objects:
            obj.update(dt)

        # 3. Collisions
        self.resolve_collisions(objects)

    # ---------- FORCES ----------

    def apply_gravity(self, objects, dt):
        for obj in objects:
            if getattr(obj, "mass", 0) > 0:
                obj.vy += self.gravity_y * dt

    # ---------- COLLISION PIPELINE ----------

    def resolve_collisions(self, objects):
        n = len(objects)
        for i in range(n):
            for j in range(i + 1, n):
                a = objects[i]
                b = objects[j]

                if self.aabb_overlap(a, b):
                    normal, penetration = self.compute_aabb_contact(a, b)
                    if penetration > 0:
                        self.positional_correction(a, b, normal, penetration)
                        did_impulse = self.resolve_impulse(a, b, normal)
                        if did_impulse:
                            self.apply_friction(a, b, normal)

    # ---------- AABB HELPERS ----------

    def aabb_overlap(self, a, b):
        return (
            a.x < b.x + b.width and
            a.x + a.width > b.x and
            a.y < b.y + b.height and
            a.y + a.height > b.y
        )

    def compute_aabb_contact(self, a, b):
        # Half extents
        a_half_w = a.width / 2
        a_half_h = a.height / 2
        b_half_w = b.width / 2
        b_half_h = b.height / 2

        # Centers
        a_cx = a.x + a_half_w
        a_cy = a.y + a_half_h
        b_cx = b.x + b_half_w
        b_cy = b.y + b_half_h

        # Differences
        dx = b_cx - a_cx
        dy = b_cy - a_cy

        # Overlap on each axis
        overlap_x = a_half_w + b_half_w - abs(dx)
        overlap_y = a_half_h + b_half_h - abs(dy)

        if overlap_x < 0 or overlap_y < 0:
            return (0.0, 0.0), 0.0  # no penetration

        # Choose axis of minimum penetration
        if overlap_x < overlap_y:
            penetration = overlap_x
            if dx > 0:
                normal = (-1.0, 0.0)
            else:
                normal = (1.0, 0.0)
        else:
            penetration = overlap_y
            if dy > 0:
                normal = (0.0, -1.0)
            else:
                normal = (0.0, 1.0)

        

        return normal, penetration

    # ---------- POSITIONAL CORRECTION ----------

    def positional_correction(self, a, b, normal, penetration):
        percent = 0.7
        slop = 0.01
        correction_mag = max(penetration - slop, 0) * percent

        # ❗ DO NOT mass-weight positional correction
        # It must fully separate objects regardless of mass
        cx = correction_mag * normal[0]
        cy = correction_mag * normal[1]

        a.x -= cx
        a.y -= cy
        b.x += cx
        b.y += cy

    # ---------- IMPULSE RESOLUTION ----------

    def resolve_impulse(self, a, b, normal):
        nx, ny = normal

        # Relative velocity
        rvx = b.vx - a.vx
        rvy = b.vy - a.vy

        # Relative velocity along normal
        vel_along_normal = rvx * nx + rvy * ny
        if vel_along_normal > 0:
            return  False# already separating

        # Restitution (bounciness)
        e = min(getattr(a, "restitution", 0.0),
                getattr(b, "restitution", 0.0))

        inv_mass_a = 0.0 if getattr(a, "mass", 0) == 0 else 1.0 / a.mass
        inv_mass_b = 0.0 if getattr(b, "mass", 0) == 0 else 1.0 / b.mass
        inv_mass_sum = inv_mass_a + inv_mass_b
        if inv_mass_sum == 0:
            return False

        # Impulse scalar
        j = -(1.0 + e) * vel_along_normal
        j /= inv_mass_sum

        impulse_x = j * nx
        impulse_y = j * ny

        a.vx -= impulse_x * inv_mass_a
        a.vy -= impulse_y * inv_mass_a
        b.vx += impulse_x * inv_mass_b
        b.vy += impulse_y * inv_mass_b

        if abs(a.vx) < 0.01: a.vx = 0
        if abs(a.vy) < 0.01: a.vy = 0
        if abs(b.vx) < 0.01: b.vx = 0
        if abs(b.vy) < 0.01: b.vy = 0

        return True

    # ---------- FRICTION ----------

    def apply_friction(self, a, b, normal):
        nx, ny = normal

        # Relative velocity
        rvx = b.vx - a.vx
        rvy = b.vy - a.vy

        # Tangent vector
        vel_along_normal = rvx * nx + rvy * ny
        tx = rvx - vel_along_normal * nx
        ty = rvy - vel_along_normal * ny

        mag_t = math.hypot(tx, ty)
        if mag_t == 0:
            return

        tx /= mag_t
        ty /= mag_t

        inv_mass_a = 0.0 if getattr(a, "mass", 0) == 0 else 1.0 / a.mass
        inv_mass_b = 0.0 if getattr(b, "mass", 0) == 0 else 1.0 / b.mass
        inv_mass_sum = inv_mass_a + inv_mass_b
        if inv_mass_sum == 0:
            return

        # Friction magnitude (Coulomb model)
        # Use dynamic friction here; you could add static vs dynamic logic.
        jt = - (rvx * tx + rvy * ty)
        jt /= inv_mass_sum

        mu = self.dynamic_friction
        jt = max(-mu * abs(jt), min(mu * abs(jt), jt))

        fx = jt * tx
        fy = jt * ty

        a.vx -= fx * inv_mass_a
        a.vy -= fy * inv_mass_a
        b.vx += fx * inv_mass_b
        b.vy += fy * inv_mass_b