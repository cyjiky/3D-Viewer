from tkinter import StringVar, BooleanVar
from const import SHAPES

class Store:
    def __init__(self):
        self.curr_tool: StringVar = StringVar(value='Cube')
        self.wireframe: BooleanVar = BooleanVar(value=False)
        self.show_edges: BooleanVar = BooleanVar(value=False)
        self.autorotate: BooleanVar = BooleanVar(value=False)

    @property
    def points(self):
        return SHAPES[self.curr_tool.get()]['points']

    @property
    def edges(self):
        return SHAPES[self.curr_tool.get()]['edges']

    @property
    def faces(self):
        return SHAPES[self.curr_tool.get()]['faces']