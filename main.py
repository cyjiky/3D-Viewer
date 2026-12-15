import math
import tkinter as tk

from const import SHAPES, ACTIONS
from widgets.toolbar import Toolbar

class Main:
    def __init__(self, root):
        self.root = root
        self.root.title("3D-Viewer")
        self.root.geometry("800x645")
        self.root.configure(bg="#0f0f14")

        self._toolbar = Toolbar(
            root, 
            SHAPES, 
            ACTIONS
        )

if __name__ == "__main__":
    root = tk.Tk()
    app = Main(root)
    root.mainloop()