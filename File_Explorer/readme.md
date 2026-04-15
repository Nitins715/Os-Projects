# 📁 File Explorer Project

A Python file explorer project featuring both a command-line interface (CLI) and a Streamlit-based web graphical user interface (GUI). 

## Features

- **Dual Interfaces**: Choose between a Streamlit web app (`app.py`) or an interactive CLI (`file_explorer.py`).
- **File Navigation**: Browse your directories, view folder contents, and navigate up and down the file system.
- **File Management**: Create new files and folders dynamically.
- **Content Viewer**: Read text-based files directly within the CLI or the Streamlit web app.
- **Dummy Data Generator**: Automatically creates dummy directories ("My Documents", "Work_Projects", "School_Notes", "My Music") to test functionality safely on the first run.

## Prerequisites

- [Python 3.7+](https://www.python.org/downloads/)
- [Streamlit](https://streamlit.io/) (for the web app version)

To install the required dependencies (only Streamlit is needed), run:
```bash
pip install streamlit
```

## Usage

### 🌐 Streamlit GUI File Explorer

Run the Streamlit application using the following command:

```bash
streamlit run app.py
```

This will launch a local web server (usually at `http://localhost:8501`) where you can interactively explore files via a user-friendly sidebar and main view.

### 💻 Command Line Interface (CLI) File Explorer

Run the command-line application using:

```bash
python file_explorer.py
```

The CLI supports the following interactive commands:
- `list` - Shows all files and folders in the current directory, including their size and type.
- `open [folder_name]` - Navigates into the specified folder.
- `up` - Navigates to the parent directory.
- `read [file_name]` - Displays the content of the specified text file.
- `create [name]` - Creates a new file (if a file extension like `.txt` is provided) or a directory.
- `exit` - Closes the application.
