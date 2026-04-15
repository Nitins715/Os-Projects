import streamlit as st
import os
import datetime

# --- Utility Functions ---

def create_dummy_files(base_dir="My Documents"):
    """Creates dummy directories and files for testing."""
    if not os.path.exists(base_dir):
        os.makedirs(os.path.join(base_dir, "Work_Projects"), exist_ok=True)
        os.makedirs(os.path.join(base_dir, "School_Notes"), exist_ok=True)
        os.makedirs(os.path.join(base_dir, "My Music"), exist_ok=True)
        with open(os.path.join(base_dir, "todo_list.txt"), "w") as f:
            f.write("1. Finish Streamlit App\n2. Submit Code Review\n")
        with open(os.path.join(base_dir, "My Music", "song_lyrics.txt"), "w") as f:
            f.write("La la la...")
        with open(os.path.join(base_dir, "large_data_file.dat"), "wb") as f:
            f.write(b'\0' * (5 * 1024 * 1024)) 
        return True
    return False

def format_size(size):
    """Converts file size in bytes to a human-readable format (B, KB, MB, GB)."""
    if size is None or size == 0:
        return "0 B"
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    i = 0
    while size >= 1024.0 and i < len(units) - 1:
        size /= 1024.0
        i += 1
    return f"{size:.2f} {units[i]}"

# --- Streamlit Session State Management ---

if 'current_path' not in st.session_state:
    st.session_state.current_path = os.getcwd()
    st.session_state.current_content = None 

# --- Path and Content Management ---

def set_path(new_path):
    """Callback function to update the current path."""
    st.session_state.current_path = new_path
    st.session_state.current_content = None 
    st.rerun() # Rerun to instantly update main view

def read_file_content(file_path, filename):
    """Callback function to read and set file content for display."""
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
        st.session_state.current_content = {"name": filename, "content": content}
    except UnicodeDecodeError:
        st.session_state.current_content = {"name": filename, "content": "**[Binary or Unreadable File Content]** - Cannot display non-text file content."}
    except Exception as e:
        st.session_state.current_content = {"name": filename, "content": f"**[Error Reading File]** - {e}"}
    st.rerun() # Rerun to instantly show content

def handle_creation(item_name, item_type):
    """Handles the creation of a new file or directory."""
    if not item_name:
        st.error("Please provide a name for the new item.")
        return
        
    new_item_path = os.path.join(st.session_state.current_path, item_name)

    if os.path.exists(new_item_path):
        st.warning(f"Item '{item_name}' already exists.")
        return

    try:
        if item_type == "file":
            with open(new_item_path, 'w') as f:
                f.write(f"New file created on {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
            st.success(f"➕ File '{item_name}' created successfully!")
        elif item_type == "directory":
            os.makedirs(new_item_path)
            st.success(f"➕ Directory '{item_name}' created successfully!")
        
        st.rerun() # Rerun to show the new item in the list immediately

    except Exception as e:
        st.error(f"❌ Error creating {item_type} '{item_name}': {e}")
        
# --- Main App Rendering ---

def render_file_explorer():
    """Renders the Streamlit UI."""
    st.title("📁 Streamlit File Explorer")
    
    # 1. Sidebar - Navigation and Creation
    st.sidebar.header("Navigation")
    
    # Up button
    parent_path = os.path.dirname(st.session_state.current_path)
    if parent_path != st.session_state.current_path:
        if st.sidebar.button("⬆️ Up one level"):
            set_path(parent_path)
    else:
        st.sidebar.info("Already at the root directory.")

    # Current path display
    st.sidebar.markdown(f"**Current Directory:**")
    st.sidebar.code(st.session_state.current_path, language="text")
    
    # Refresh button
    if st.sidebar.button("🔄 Refresh List"):
        st.session_state.current_content = None # Clear content on refresh
        st.rerun()
        
    st.sidebar.markdown("---")
    
    # Creation Form
    st.sidebar.header("➕ Create New Item")
    with st.sidebar.form("create_form"):
        new_item_name = st.text_input("Name (e.g., folder_name or new_file.txt)")
        col_file, col_dir = st.columns(2)
        
        with col_file:
            submitted_file = st.form_submit_button("Create File 📄")
        with col_dir:
            submitted_dir = st.form_submit_button("Create Folder 📂")
            
        if submitted_file:
            handle_creation(new_item_name, "file")
        if submitted_dir:
            handle_creation(new_item_name, "directory")

    # 2. Main Content Area - File/Folder Listing
    st.subheader(f"Contents of `{os.path.basename(st.session_state.current_path)}`")
    
    try:
        items = os.listdir(st.session_state.current_path)
        items.sort()
        
        # Table Header
        col1, col2, col3, col4 = st.columns([0.4, 0.2, 0.2, 0.2])
        col1.markdown("**Name**")
        col2.markdown("**Type**")
        col3.markdown("**Size**")
        col4.markdown("**Action**")
        st.markdown("---")
        
        # List Items
        for item in items:
            item_path = os.path.join(st.session_state.current_path, item)
            name_col, type_col, size_col, action_col = st.columns([0.4, 0.2, 0.2, 0.2])
            
            if os.path.isdir(item_path):
                name_col.markdown(f"**📂 {item}**")
                type_col.markdown("DIR")
                size_col.markdown("-")
                action_col.button("Open", key=f"open_{item}", on_click=set_path, args=(item_path,))
            
            elif os.path.isfile(item_path):
                try:
                    size = os.path.getsize(item_path)
                    size_str = format_size(size)
                    name_col.markdown(f"📄 {item}")
                    type_col.markdown("FILE")
                    size_col.markdown(size_str)
                    action_col.button("Read", key=f"read_{item}", on_click=read_file_content, args=(item_path, item))
                except OSError:
                    name_col.markdown(f"📄 {item}")
                    type_col.markdown("FILE")
                    size_col.markdown("N/A")
                    action_col.markdown("")
                
            else:
                name_col.markdown(f"❓ {item}")
                type_col.markdown("UNKNOWN")
                size_col.markdown("-")
                action_col.markdown("")
                
    except PermissionError:
        st.error(f"❌ Permission Denied: Cannot access '{st.session_state.current_path}'.")
    except Exception as e:
        st.error(f"An unexpected error occurred: {e}")

    # 3. File Content Display Area
    if st.session_state.current_content:
        st.markdown("---")
        st.header(f"Content: `{st.session_state.current_content['name']}`")
        st.code(st.session_state.current_content['content'], language="text")

# --- App Execution ---

if __name__ == "__main__":
    if create_dummy_files():
        st.sidebar.success("✅ Dummy files created for testing!")
    
    render_file_explorer()