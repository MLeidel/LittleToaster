#!/bin/python3

'''
example3.py demostrates 'toast' function for tkinter GUIs
'''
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
