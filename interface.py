import tkinter as tk
from tkinter import ttk, messagebox, simpledialog

import operations as ops


class FileManagerApp:
    def __init__(self, root):
        self.root = root
        self.current_file = None   # name of the file open in the editor

        root.title("File Manager")
        root.geometry("820x600")
        root.minsize(640, 400)

        self.build_ui()
        self.refresh_list()
        root.bind("<Control-s>", lambda event: self.save_file())   # Ctrl+S shortcut

    # ------------------------------------------------------------------
    # Building the window
    # ------------------------------------------------------------------
    def build_ui(self):
        # Status bar is packed first so it always stays at the bottom
        self.status = tk.StringVar(value="Ready")
        ttk.Label(self.root, textvariable=self.status, relief="sunken",anchor="w", padding=(8, 2)).pack(side="bottom", fill="x")

        # ----- Left side: file list and buttons -----
        left = ttk.Frame(self.root, padding=10)
        left.pack(side="left", fill="y")

        ttk.Label(left, text="Files", font=("Segoe UI", 12, "bold")).pack(anchor="w")

        list_frame = ttk.Frame(left)
        list_frame.pack(fill="y", expand=True, pady=6)

        self.listbox = tk.Listbox(list_frame, width=28, exportselection=False)
        scrollbar = ttk.Scrollbar(list_frame, command=self.listbox.yview)
        self.listbox.config(yscrollcommand=scrollbar.set)
        self.listbox.pack(side="left", fill="y", expand=True)
        scrollbar.pack(side="right", fill="y")
        self.listbox.bind("<<ListboxSelect>>", self.on_select)   # click a file = open it

        ttk.Button(left, text="New File", command=self.new_file).pack(fill="x", pady=2)
        ttk.Button(left, text="Delete File", command=self.delete_file).pack(fill="x", pady=2)
        ttk.Button(left, text="Refresh", command=self.refresh_list).pack(fill="x", pady=2)

        # ----- Right side: editor -----
        right = ttk.Frame(self.root, padding=10)
        right.pack(side="left", fill="both", expand=True)

        self.title_label = ttk.Label(right, text="No file selected",font=("Segoe UI", 12, "bold"))
        self.title_label.pack(anchor="w")

        text_frame = ttk.Frame(right)
        text_frame.pack(fill="both", expand=True, pady=6)

        self.text = tk.Text(text_frame, wrap="word", font=("Consolas", 11),undo=True, state="disabled")
        text_scroll = ttk.Scrollbar(text_frame, command=self.text.yview)
        self.text.config(yscrollcommand=text_scroll.set)
        self.text.pack(side="left", fill="both", expand=True)
        text_scroll.pack(side="right", fill="y")

        ttk.Button(right, text="Save", command=self.save_file).pack(anchor="e")

    # ------------------------------------------------------------------
    # Small helpers
    # ------------------------------------------------------------------
    def set_status(self, message):
        self.status.set(message)

    def selected_name(self):
        # Name of the file highlighted in the list, or None.
        selection = self.listbox.curselection()
        return self.listbox.get(selection[0]) if selection else None

    def set_editor_text(self, content):
        self.text.config(state="normal")
        self.text.delete("1.0", tk.END)
        self.text.insert("1.0", content)

    def clear_editor(self):
        self.text.config(state="normal")
        self.text.delete("1.0", tk.END)
        self.text.config(state="disabled")
        self.current_file = None
        self.title_label.config(text="No file selected")

    # ------------------------------------------------------------------
    # Actions (each one matches a menu option from the console version)
    # ------------------------------------------------------------------
    def refresh_list(self):
        # View all files.
        self.listbox.delete(0, tk.END)
        for name in ops.list_files():
            self.listbox.insert(tk.END, name)
        self.set_status(f"{self.listbox.size()} file(s) found")

    def new_file(self):
        name = simpledialog.askstring("New File", "Enter file name:")
        if name is None:   # user pressed Cancel
            return

        try:
            created = ops.create_file(name)
        except FileExistsError:
            messagebox.showwarning("Already exists", f"'{name}' already exists.")
        except ValueError as error:
            messagebox.showerror("Invalid name", str(error))
        except Exception:
            messagebox.showerror("Error", "Could not create the file.")
        else:
            self.refresh_list()
            self.select_in_list(created)
            self.open_file(created)
            self.set_status(f"Created {created}")

    def select_in_list(self, name):
        names = list(self.listbox.get(0, tk.END))
        if name in names:
            index = names.index(name)
            self.listbox.selection_clear(0, tk.END)
            self.listbox.selection_set(index)
            self.listbox.see(index)

    def on_select(self, event):
        name = self.selected_name()
        if name:
            self.open_file(name)

    def open_file(self, name):
        # Read a file and show it in the editor.
        try:
            content = ops.read_file(name)
        except FileNotFoundError:
            messagebox.showerror("Not found", f"'{name}' no longer exists.")
            self.refresh_list()
            self.clear_editor()
        except Exception:
            messagebox.showerror("Error", "Could not read this file.")
        else:
            self.current_file = name
            self.title_label.config(text=name)
            self.set_editor_text(content)
            self.set_status(f"Opened {name}")

    def save_file(self):
        # Edit a file (save what is typed in the editor).
        if not self.current_file:
            messagebox.showinfo("Save", "Open a file first.")
            return

        content = self.text.get("1.0", "end-1c")   # end-1c skips the extra newline
        try:
            ops.save_file(self.current_file, content)
        except FileNotFoundError:
            messagebox.showerror("Not found", f"'{self.current_file}' no longer exists.")
        except Exception:
            messagebox.showerror("Error", "Could not save the file.")
        else:
            self.set_status(f"Saved {self.current_file}")

    def delete_file(self):
        # Delete a file.
        name = self.selected_name()
        if not name:
            messagebox.showinfo("Delete", "Select a file first.")
            return
        if not messagebox.askyesno("Confirm delete", f"Delete '{name}'?"):
            return

        try:
            ops.delete_file(name)
        except FileNotFoundError:
            messagebox.showerror("Not found", f"'{name}' no longer exists.")
        except Exception:
            messagebox.showerror("Error", "Could not delete the file.")
        else:
            if name == self.current_file:
                self.clear_editor()
            self.refresh_list()
            self.set_status(f"Deleted {name}")