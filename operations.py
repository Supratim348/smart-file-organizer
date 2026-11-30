import os

# Files are stored in a "files" folder next to this script, so the app
# never lists or deletes its own source code.
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
WORKSPACE = os.path.join(BASE_DIR, "New folder")


def ensure_workspace():
    # Create the 'files' folder if it does not exist yet.
    os.makedirs(WORKSPACE, exist_ok=True)


def _safe_path(filename):
    # Return the full path of a file inside the workspace.    
    if not filename or os.path.basename(filename) != filename:
        raise ValueError("Invalid file name.")
    return os.path.join(WORKSPACE, filename)


def create_file(filename):
    # Create a new empty file. Adds .txt if no extension is given.
    filename = filename.strip()
    if filename and "." not in filename:
        filename += ".txt"

    path = _safe_path(filename)
    with open(path, "x"):   # "x" mode = create, fail if the file already exists
        pass
    return filename


def list_files():
    # Return a sorted list of all file names in the workspace.
    ensure_workspace()
    return sorted(
        name for name in os.listdir(WORKSPACE)
        if os.path.isfile(os.path.join(WORKSPACE, name))
    )


def read_file(filename):
    # Return the text content of a file.
    with open(_safe_path(filename), "r", encoding="utf-8") as f:
        return f.read()


def save_file(filename, content):
    # Overwrite a file with new content. The file must already exist.
    path = _safe_path(filename)
    if not os.path.exists(path):
        raise FileNotFoundError(filename)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)


def delete_file(filename):
    # Delete a file. Raises FileNotFoundError if it does not exist.
    os.remove(_safe_path(filename))
