# file_utils.py
#   # For reading/writing Python files



### 🧰 File Utilities (`utils/file_utils.py`)

# utils/file_utils.py

import os

def read_code(file_path):
    with open(file_path, "r") as file:
        return file.read()

def append_to_file(file_path, content):
    os.makedirs(os.path.dirname(file_path), exist_ok=True)
    with open(file_path, "a") as f:
        f.write("\n\n" + content + "\n")
