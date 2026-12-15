from tkinter import *
from tkinter import ttk

# https://www.tutorialspoint.com/article/how-do-i-display-tooltips-in-tkinter
class ToolTip:
    def __init__(self, widget: Widget, text):
        self.widget = widget
        self.text = text
        self.tooltip = None
        self.widget.bind("<Enter>", self.show_tooltip)
        self.widget.bind("<Leave>", self.hide_tooltip)
    
    def show_tooltip(self, event: Widget) -> None:
        x = self.widget.winfo_rootx() + 20
        y = self.widget.winfo_rooty() + 20
        
        self.tooltip: Toplevel = Toplevel()
        self.tooltip.wm_overrideredirect(True)
        self.tooltip.wm_geometry(f"+{x}+{y}")
        
        label = Label(
            self.tooltip, 
            text=self.text,
            relief="solid", 
            borderwidth=1,
            font=("Arial", 8)
        )
        label.pack()
    
    def hide_tooltip(self, event: Widget) -> None:
        if self.tooltip:
            self.tooltip.destroy()
            self.tooltip = None