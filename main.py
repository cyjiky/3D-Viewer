from tkinter import *
from tkinter import ttk

from const import SHAPES, ACTIONS
from widgets.toolbar import Toolbar
from render import Render

class Main:
    def __init__(self, root):
        self.root = root
        self.root.title("3D-Viewer")
        self.root.geometry("800x645")
        self.root.configure(bg="#0f0f14")

        self.curr_tool: StringVar = StringVar(value='---')

        self._toolbar = Toolbar(
            root, 
            SHAPES, 
            ACTIONS,
            curr_tool=self.curr_tool
        )

        # Canvas 
        self.canvas = Canvas(self.root, bg='#0f0f14')
        self.canvas.pack(fill=BOTH, expand=1)
        self.canvas.update()

        self.scale = 1000 # Cube Size
        self.distance = 8

        self.cube_points = [
            [-1, -1, -1], [1, -1, -1], [1, 1, -1], [-1, 1, -1],
            [-1, -1, 1], [1, -1, 1], [1, 1, 1], [-1, 1, 1],
        ]

        self.cube_edges = [
            [0, 1], 
            [1, 2], 
            [2, 3],
            [3, 0], 
            [4, 5], 
            [5, 6], 
            [6, 7],
            [7, 4],
            [0, 4],
            [1, 5], 
            [2, 6], 
            [3, 7]
        ]

        self._render = Render(
            root=root,
            canvas=self.canvas, 
            points=self.cube_points, 
            edges=self.cube_edges
        )

    
if __name__ == "__main__":
    root = Tk()
    app = Main(root)
    root.mainloop()