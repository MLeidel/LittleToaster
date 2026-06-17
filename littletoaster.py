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
