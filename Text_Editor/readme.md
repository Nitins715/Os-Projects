# Text Editor Tycoon

A lightweight, web-based text editor built using Streamlit. This application allows you to manage text files stored centrally within a configured root directory right from your browser.

## Features

- **File Explorer**: Browse files intuitively via the left sidebar.
- **Create & Manage Files**: Quickly create new text files, open existing ones, save changes, or delete files entirely.
- **Tabbed Editing**: Maintain multiple files open concurrently and easily context-switch using tabs.
- **Save & Revert**: Make changes confidently with options to "Save" or "Revert" to the last saved state.
- **Search & Replace**: A built-in feature to quickly find text within the active tab and replace it.

## Tech Stack

- **Frontend & UI**: [Streamlit](https://streamlit.io/)
- **Backend File Management**: Python's native `os` module
- Additional libraries per environment setup (e.g., pandas, plotly, pygments)

## Installation and Setup

### 1. Prerequisites
Make sure you have Python installed locally.

### 2. Clone the Repository
Clone the directory locally if you haven't already.
```bash
git clone
cd Text_Editor
```

### 3. Install Requirements
You need to install the project dependencies. It is recommended to use a virtual environment.
```bash
pip install -r requirements.txt
```

### 4. Run the Application
You can start the Text Editor Tycoon with the `streamlit run` command:
```bash
streamlit run app.py
```

## Usage
- Start the server using the method above.
- In your browser, navigate to the local server address (usually `http://localhost:8501`).
- The left sidebar is your **File Explorer**. Under "Root: files", use the textual input box to type a filename (e.g., `test.txt`) and click **Create** to make a new file.
- Use the **Open** buttons on the sidebar to bring files into your active tabs.
- Click the **Tabs** at the top to switch between files.
- You can find **Save**, **Revert**, and **Delete File** actions directly below the text area inside an open file.
- Look further down the panel for the **Search & Replace** function when editing a file.

## Note
By default, the application will create a directory named `files` in the same directory as `app.py`. All created text files are saved explicitly within this directory to sandbox editing space. You can modify this by changing the `ROOT_DIR` variable inside `utils.py`.