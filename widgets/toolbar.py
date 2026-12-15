from tkinter import *
from tkinter import ttk

# from .toolbar_tip import ToolTip

class Toolbar:
    def __init__(self, root, obj_arr, actions_arr, store):
        self.root = root
        self.OBJ = obj_arr
        self.ACTIONS = actions_arr
        self.store = store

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
            "bg": "#252934",
            "fg": "#ffffff",
            "activebackground": "#363c4d",
            "activeforeground": "#ffffff",
            "highlightthickness": 1,
            "highlightbackground": "#3e4556",
            "highlightcolor": "#2d7dd2",
            "relief": FLAT,
            "indicatoron": False,
            "font": ("Segoe UI", 10, "bold"),
            "padx": 12,
            "pady": 4,
            "width": 11,
            "anchor": "w",
            "cursor": "hand2",
        }
        self.menu_dropdown_style = {
            "tearoff": 0,
            "bg": "#252934",
            "fg": "#e2e6f0",
            "activebackground": "#2d7dd2",
            "activeforeground": "#ffffff",
            "selectcolor": "#2d7dd2",
            "relief": SOLID,
            "font": ("Segoe UI", 10),
        }

        self.main_fnc()

    def build_button(self, root, name, var = None) -> None:
        Checkbutton(
            root, text=name, variable=var, **self.chk_style
        ).pack(side=LEFT, padx=4)

    def build_menu(self, root, *args):
        shape_menu = OptionMenu(root, self.store.curr_tool, *args)
        shape_menu.config(**self.menu_style)
        shape_menu["menu"].config(**self.menu_dropdown_style)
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
        for name, var in self.ACTIONS.items():
            var_name = var.get("var")
            self.build_button(
                root=frame,
                name=name,
                var=getattr(self.store, var_name, None) if var_name else None,
            )