import math
from tkinter import *
from tkinter import ttk

from const import SHAPES, ACTIONS
from widgets.toolbar import Toolbar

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

if __name__ == "__main__":
    root = Tk()
    app = Main(root)
    root.mainloop()