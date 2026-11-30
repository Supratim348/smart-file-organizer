# File Manager — Tkinter Desktop App

A desktop application to create, view, read, edit and delete text files from a simple graphical interface. Built with Python and Tkinter, with no external dependencies.

## Features

- **Create** new text files (`.txt` is added automatically)
- **View** all files in a scrollable list
- **Read** a file by clicking it
- **Edit and save** content (button or `Ctrl+S`)
- **Delete** with a confirmation prompt
- Status bar showing the result of every action
- Friendly error messages for duplicate, missing or invalid file names

## Project Structure

```
file_manager_app/
├── main.py              # Entry point, starts the app
├── interface.py         # Tkinter window (buttons, list, editor)
├── operations.py        # File logic (create, list, read, save, delete)
├── README.md
├── .gitignore
└── files/               # Created automatically; your files are stored here
```

## How to Run

Requires Python 3.8 or newer. Tkinter ships with the standard Python installer on Windows and macOS (on Linux: `sudo apt install python3-tk`).

```bash
python main.py
```

## How It Works

The code is split into two layers:

| File | Responsibility |
|---|---|
| `operations.py` | Pure file logic. Raises errors, knows nothing about the UI. |
| `interface.py` | Draws the window, calls the functions above, and shows messages. |
| `main.py` | Creates the window and starts the event loop. |

Keeping logic and interface separate makes each part easy to read, test and change.

## Concepts Used

- Python file I/O (`open` with `x`, `r`, `w` modes)
- Exception handling (`try / except / else`)
- Tkinter widgets: `Listbox`, `Text`, `Button`, `Scrollbar`, message dialogs
- Event-driven programming (button commands, list selection and key bindings)
- Modular code design (separation of logic and UI)
- Input validation (blocks empty names and folder paths such as `../file.txt`)

## Possible Improvements

- Warn before switching files with unsaved changes
- Search or filter the file list
- Rename a single file or in bulk
- Support for subfolders
