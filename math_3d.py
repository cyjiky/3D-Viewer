import math

class Vector3:
    def __init__(self) -> None:
        self.scale = 1000
        self.distance = 8

    def project_point(self, x, y,z):
        factor = self.scale / (self.distance - z)

        px = x * factor + self.canvas.winfo_width() / 2
        py = y * factor + self.canvas.winfo_height() / 2

        return int(px), int(py)

    def rotate_x(self, x, y, z, angle):
        rad = math.radians(angle)
        cosa, sina = math.cos(rad), math.sin(rad)

        y_new = y * cosa - z * sina
        z_new = y * sina + z * cosa 

        return x, y_new, z_new

    def rotate_y(self, x, y, z, angle):
        rad = math.radians(angle)
        cosa, sina = math.cos(rad), math.sin(rad)

        x_new = x * cosa + z * sina
        z_new = -x * sina + z * cosa 

        return x_new, y, z_new

    def rotate_z(self, x, y, z, angle):
        rad = math.radians(angle)
        cosa, sina = math.cos(rad), math.sin(rad)

        x_new = x * cosa - y * sina
        y_new = x * sina + y * cosa 

        return x_new, y_new, z

    