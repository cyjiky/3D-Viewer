from tkinter import *
from tkinter import ttk

from math_3d import Vector3

class Render(Vector3):
    def __init__(self, root, canvas, store, speed: int | None = None):
        super().__init__()
        self.root = root
        self.canvas = canvas
        self.store = store
        self.speed = speed

        self.angle_x = 0
        self.angle_y = 0
        self.angle_z = 0

        self._animate()

    def _draw(self):
        self.canvas.delete('all')

        rotated_points = []
        for x, y, z in self.store.points:
            x, y, z = self.rotate_x(x, y, z, self.angle_x)
            x, y, z = self.rotate_y(x, y, z, self.angle_y)
            x, y, z = self.rotate_z(x, y, z, self.angle_z)

            rotated_points.append((x, y, z))

        projected_points = [self.project_point(x, y, z) for x, y, z in rotated_points]

        if self.store.wireframe.get():
            for edge in self.store.edges:
                p1 = projected_points[edge[0]]
                p2 = projected_points[edge[1]]
                self.canvas.create_line(p1[0], p1[1], p2[0], p2[1], fill='white', width=2)
            return 

        faces_to_draw = []
        for face_idx, color in self.store.faces:
            avg_z = sum(rotated_points[i][2] for i in face_idx) / len(face_idx)
            coords = [coord for i in face_idx for coord in projected_points[i]]
            faces_to_draw.append((avg_z, coords, color))

        faces_to_draw.sort(key=lambda item: item[0])

        show_edges = self.store.show_edges.get()
        for _, coords, color in faces_to_draw:
            outline = 'white' if show_edges else color
            self.canvas.create_polygon(coords, fill=color, outline=outline, width=2)

    def _animate(self):
        if self.store.autorotate.get():
            self.angle_x += 1 
            self.angle_y += 1
            self.angle_z += 1

        self._draw()
        self.root.after(self.speed, self._animate)