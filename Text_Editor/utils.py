import os

# FIXED ROOT DIRECTORY
# All files will be created/edited INSIDE this folder only.
# Change this if you want a different location.

ROOT_DIR = "files"

if not os.path.exists(ROOT_DIR):
    os.makedirs(ROOT_DIR)

# FILE LISTING
def list_files():
    try:
        files = [f for f in os.listdir(ROOT_DIR) if os.path.isfile(os.path.join(ROOT_DIR, f))]
        files.sort()
        return files
    except Exception:
        return []

# FILE READ
def read_file(filename):
    path = os.path.join(ROOT_DIR, filename)
    if not os.path.exists(path):
        return ""

    try:
        with open(path, "r", encoding="utf-8") as f:
            return f.read()
    except Exception as e:
        return f"[Error reading file: {e}]"

# FILE WRITE
def write_file(filename, content):
    path = os.path.join(ROOT_DIR, filename)
    try:
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)
    except Exception as e:
        print(f"Error writing file: {e}")

# FILE DELETE
def delete_file(filename):
    path = os.path.join(ROOT_DIR, filename)
    try:
        if os.path.exists(path):
            os.remove(path)
    except Exception as e:
        print(f"Error deleting file: {e}")

# FILE RENAME
def rename_file(old_name, new_name):
    old_path = os.path.join(ROOT_DIR, old_name)
    new_path = os.path.join(ROOT_DIR, new_name)

    if not os.path.exists(old_path):
        return False

    try:
        os.rename(old_path, new_path)
        return True
    except Exception:
        return False