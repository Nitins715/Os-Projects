import streamlit as st
import os
from utils import (
    ROOT_DIR,
    list_files,
    read_file,
    write_file,
    delete_file,
    rename_file,
)

# Initial Setup
st.set_page_config(page_title="Text Editor Tycoon", layout="wide")

if "tabs" not in st.session_state:
    st.session_state.tabs = [] 
if "active_tab" not in st.session_state:
    st.session_state.active_tab = None
if "file_contents" not in st.session_state:
    st.session_state.file_contents = {}
if "last_saved" not in st.session_state:
    st.session_state.last_saved = {}

# Sidebar — File Explorer
st.sidebar.title("📁 File Explorer")
st.sidebar.caption(f"Root: {ROOT_DIR}")

# List files in root folder
files = list_files()

# Open file buttons
for f in files:
    if st.sidebar.button(f"Open {f}"):
        content = read_file(f)
        st.session_state.file_contents[f] = content
        st.session_state.last_saved[f] = content
        if f not in st.session_state.tabs:
            st.session_state.tabs.append(f)
        st.session_state.active_tab = f

# Create new file
st.sidebar.subheader("Create New File")
new_file = st.sidebar.text_input("Filename (example: note.txt)")
if st.sidebar.button("Create"):
    if new_file.strip():
        if not os.path.exists(os.path.join(ROOT_DIR, new_file)):
            write_file(new_file, "")
            st.success(f"Created {new_file}")
            st.session_state.tabs.append(new_file)
            st.session_state.file_contents[new_file] = ""
            st.session_state.last_saved[new_file] = ""
            st.session_state.active_tab = new_file
        else:
            st.sidebar.error("File already exists.")

# Tabs Top Bar
st.title("✍️ Text Editor Tycoon")

if st.session_state.tabs:
    active = st.radio(
        "Open Tabs",
        st.session_state.tabs,
        index=st.session_state.tabs.index(st.session_state.active_tab) if st.session_state.active_tab in st.session_state.tabs else 0,
        horizontal=True,
    )
    st.session_state.active_tab = active
else:
    st.info("Open or create a file from the sidebar.")

# Editor Panel
if st.session_state.active_tab:
    fname = st.session_state.active_tab
    text = st.text_area(
        f"Editing — {fname}",
        value=st.session_state.file_contents.get(fname, ""),
        height=400,
        key=f"editor_{fname}",
    )

    # Update content
    st.session_state.file_contents[fname] = text

    col1, col2, col3 = st.columns(3)

    # Save
    with col1:
        if st.button("💾 Save"):
            write_file(fname, text)
            st.session_state.last_saved[fname] = text
            st.success("Saved!")

    # Revert
    with col2:
        if st.button("↩ Revert"):
            st.session_state.file_contents[fname] = st.session_state.last_saved.get(fname, "")
            st.rerun()

    # Delete file
    with col3:
        if st.button("🗑 Delete File"):
            delete_file(fname)
            st.session_state.tabs.remove(fname)
            st.session_state.active_tab = None
            st.success("File deleted.")
            st.rerun()

    st.markdown("---")

    # Search & Replace
    st.subheader("🔍 Search & Replace")
    search = st.text_input("Search text:")
    replace = st.text_input("Replace with:")

    if st.button("Replace All"):
        updated = text.replace(search, replace)
        st.session_state.file_contents[fname] = updated
        st.rerun()

else:
    st.write("Select a tab to start editing.")