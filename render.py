import math
from tkinter import *
from tkinter import ttk

from math_3d import Vector3

class Render(Vector3):
    def __init__(self, root, canvas, points, edges):
        super().__init__()
        self.root = root
        self.canvas = canvas
        self.points = points
        self.edges = edges

        self.angle_x = 0
        self.angle_y = 0
        self.angle_z = 0

        self._animate()

    def _draw(self):
        self.canvas.delete('all')

        rotated_points = []
        for x, y, z in self.points:
            x, y, z = self.rotate_x(x, y, z, self.angle_x)
            x, y, z = self.rotate_y(x, y, z, self.angle_y)
            x, y, z = self.rotate_z(x, y, z, self.angle_z)

            rotated_points.append((x, y, z))

        projected_points = [self.project_point(x, y, z) for x, y, z in rotated_points]
        for edge in self.edges:
            p1 = projected_points[edge[0]]
            p2 = projected_points[edge[1]]

            self.canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill='white', width=2)

    def _animate(self):
        self.angle_x += 1 
        self.angle_y += 1
        self.angle_z += 1

        self._draw()
        self.root.after(50, self._animate)