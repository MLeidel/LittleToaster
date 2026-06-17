# LittleToaster
Python module for app message unter window title bar

![toast image](images/toast.png "2 second toast")

```Python
"""
toast.py: a small Tkinter toast utility.

Usage:
    from tkinter import Tk
    from littletoaster import toast

    root = Tk()
    toast(root, "This is a toast message!", 2000)
"""

from tkinter import Toplevel, Label
from tkinter.font import Font

__all__ = ["toast"]

def toast(parent, t_text, 
                  t_time=2000, 
                  fz=15,
                  ff='Sans',
                  fw='bold',
                  bg='black',
                  fg='white'):
    """
    Display a small message for a short time in the upper-left corner of the
    parent window.

    - parent: a tkinter widget (usually the root window)
    - t_text: string to display
    - t_time: duration in milliseconds
    """
    if parent is None:
        raise ValueError("parent must be a tkinter widget")

    top = parent.winfo_toplevel()  # top-level window to anchor the toast
    t = Toplevel(top)
    t.geometry('+%d+%d' % (top.winfo_x(), top.winfo_y()))
    efont = Font(family=ff, size=fz, weight=fw)
    l = Label(
        t,
        text=t_text,
        font=efont,
        bg=bg,
        fg=fg
    )
    l.pack()  # or use grid() if you prefer

    t.overrideredirect(True)
    t.update_idletasks()
    top.after(t_time, t.destroy)

```

## Used in example

```Python
from tkinter import *
import os
from littletoaster import toast

class Application(Frame):
    ''' main class docstring '''
    def __init__(self, parent):
        Frame.__init__(self, parent)
        self.pack(fill=BOTH, expand=True, padx=4, pady=4)
        self.create_widgets()
        root.geometry("400x200")

    def create_widgets(self):
        ''' toast button and close button '''
        btn_close = Button(self, text='Close', command=exit)
        btn_close.grid(row=1, column=1, sticky="e")
        btn_toast = Button(self, text='toast',
                           command=lambda: toast(root,
                                                 " This is a 'toast' message! ",
                                                  2000,
                                                  fg='red',
                                                  fz=11) )
                         
        btn_toast.grid(row=2, column=1)

root = Tk()
root.title("littletoaster demo")
app = Application(root)
app.mainloop()

```
---
