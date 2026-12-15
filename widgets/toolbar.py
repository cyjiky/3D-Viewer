from tkinter import *
from tkinter import ttk

# from .toolbar_tip import ToolTip

class Toolbar:
    def __init__(self, root, obj_arr, actions_arr, curr_tool):
        self.root = root
        self.OBJ = obj_arr
        self.ACTIONS = actions_arr
        self.curr_tool = curr_tool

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
        self.menu_style = {
            'bg': "#303440",
            'fg': "#f0f0f5",
            'activebackground': "#444a5a",
            'activeforeground': "#ffffff",
            'highlightthickness': 0,
            'relief': FLAT,
            'indicatoron': False,
            'font': ("Segoe UI", 10, "bold"),
            'width': 10,
            'cursor': "hand2"
        }

        self.main_fnc()

    def build_button(self, root, name, comm = None) -> None:
        Checkbutton(
            root, text=name, command=comm, **self.chk_style
        ).pack(side=LEFT, padx=4)

    def build_menu(self, root, *args):
        shape_menu = OptionMenu(root, self.curr_tool, *args)
        shape_menu.config(**self.menu_style)
        shape_menu["menu"].config(bg="#303440", fg="#f0f0f5", font=("Segoe UI", 10))
        shape_menu.pack(side=LEFT, padx=(0, 8))

    def main_fnc(self) -> None:
        frame = Frame(
            self.root, bg="#1c1f26", height=45, padx=10, pady=6
        )
        frame.pack(side=TOP, fill=X)
        self.build_menu(
            frame,
            *self.OBJ.keys()
        )
        for x in self.ACTIONS.keys():
            self.build_button(
                root=frame, 
                name=x,
                comm=self.ACTIONS[x]['command']
            )