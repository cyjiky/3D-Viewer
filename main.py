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

        self._render = Render(
            root=root,
            canvas=self.canvas, 
            points=[], 
            edges=[]
        )

        self.curr_tool.trace_add('write', self.on_shape_change)
        self.on_shape_change()

    def on_shape_change(self, *_args):
        shape = SHAPES.get(self.curr_tool.get())

        if shape:
            self._render.points = shape['points']
            self._render.edges = shape['edges']


if __name__ == "__main__":
    root = Tk()
    app = Main(root)
    root.mainloop()