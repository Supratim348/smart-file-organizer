import tkinter as tk

import operations as ops
from interface import FileManagerApp


def main():
    ops.ensure_workspace()
    root = tk.Tk()
    FileManagerApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
