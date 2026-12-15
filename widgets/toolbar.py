from tkinter import *
from tkinter import ttk

# from .toolbar_tip import ToolTip

class Toolbar:
    def __init__(self, root, obj_arr, actions_arr):
        self.root = root
        self.OBJ = obj_arr
        self.ACTIONS = actions_arr

        self.btn_style = {
            "bg": "#303440",
            "fg": "#f0f0f5",
            "activebackground": "#444a5a",
            "activeforeground": "#ffffff",
            "relief": FLAT,
            "font": ("Segoe UI", 10, "bold"),
            "padx": 10,
            "pady": 4,
            "cursor": "hand2",
        }
        self.chk_style = {
            **self.btn_style,
            "selectcolor": "#2d7dd2",
            "indicatoron": False,
        }

        self.main_fnc()

    def btn_fnc(self, root, name, comm = None) -> None:
        Checkbutton(
            root, text=name, command=comm, **self.chk_style
        ).pack(side=LEFT, padx=4)

    def main_fnc(self) -> None:
        frame = Frame(
            self.root, bg="#1c1f26", height=45, padx=10, pady=6
        )
        frame.pack(side=TOP, fill=X)
        for x in self.ACTIONS.keys():
            self.btn_fnc(
                root=frame, 
                name=x,
                comm=self.ACTIONS[x]['command']
            )