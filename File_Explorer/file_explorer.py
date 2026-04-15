import os
import datetime

# --- Utility Functions ---

def create_dummy_files():
    """
    Creates some dummy directories and files for testing the file explorer.
    Only runs if the 'My Documents' directory doesn't already exist.
    """
    # Define the base directory for dummy files
    base_dir = "My Documents"
    
    if not os.path.exists(base_dir):
        print("Creating dummy files and folders for testing...")
        
        # Create directories
        os.makedirs(os.path.join(base_dir, "Work_Projects"), exist_ok=True)
        os.makedirs(os.path.join(base_dir, "School_Notes"), exist_ok=True)
        os.makedirs(os.path.join(base_dir, "My Music"), exist_ok=True)

        # Create files
        with open(os.path.join(base_dir, "todo_list.txt"), "w") as f:
            f.write("1. Finish OS Project\n2. Submit Assignment\n")

        with open(os.path.join(base_dir, "My Music", "song_lyrics.txt"), "w") as f:
            f.write("La la la...")
        
        print("✅ Dummy files created for testing!")
    else:
        # This message is helpful if the function is called, but files already exist
        # print("Dummy files already exist. Skipping creation.")
        pass

def format_size(size):
    """
    Converts file size in bytes to a human-readable format (B, KB, MB, GB).
    """
    if size is None:
        return ""

    # Units tuple
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    
    # Iterate through units, dividing by 1024
    for unit in units:
        if size < 1024.0:
            return f"{size:.2f} {unit}"
        size /= 1024.0
    
    # If size is enormous (TB and beyond), just return the largest unit result
    return f"{size:.2f} {units[-1]}"

# --- Main Explorer Function ---

def file_explorer():
    """
    The main loop for the command-line file explorer application.
    """
    # Setup
    create_dummy_files()
    current_path = os.getcwd()
    
    # Welcome Message
    print("\n" + "="*50)
    print("🤖 FILE EXPLORER FRIEND V1.0 (Improved)")
    print("Commands: list, open [folder], up, read [file], create [name], exit")
    print("="*50)
    
    while True:
        try:
            # Show current location and get user input
            print(f"\n📁 Location: {current_path}")
            user_input = input("Explorer > ").strip().split()
            
            if not user_input:
                continue

            # Parse command and argument
            cmd = user_input[0].lower()
            # arg is the rest of the input joined by a space, or empty string
            arg = " ".join(user_input[1:]) if len(user_input) > 1 else ""

            # --- Command Handling ---

            if cmd == "exit":
                print("Closing Explorer. Goodbye!")
                break
            
            elif cmd == "list":
                print(f"\n{'Name':<30} | {'Type':<10} | {'Size'}")
                print("-" * 55)
                
                # Use os.listdir to get files/folders in the current path
                items = os.listdir(current_path)
                
                for item in sorted(items):
                    item_path = os.path.join(current_path, item)
                    
                    # Error handling for permissions or broken links
                    if not os.path.exists(item_path):
                        print(f"❌ {item:<28} | {'UNKNOWN':<10} | {'Error'}")
                        continue

                    if os.path.isdir(item_path):
                        # Directory listing
                        print(f"📂 {item:<28} | {'DIR':<10} | {'-'}")
                    else:
                        # File listing
                        try:
                            size = os.path.getsize(item_path)
                            size_str = format_size(size)
                            print(f"📄 {item:<28} | {'FILE':<10} | {size_str}")
                        except OSError as e:
                            # Handle case where file size can't be retrieved (e.g., permission denied)
                            print(f"📄 {item:<28} | {'FILE':<10} | {'N/A'}")
                            # print(f"Error getting size for {item}: {e}") # Debugging line
                            
            elif cmd == "open":
                if not arg:
                    print("❌ Error: 'open' command requires a folder name.")
                    continue
                
                new_path = os.path.join(current_path, arg)
                
                if os.path.isdir(new_path):
                    current_path = new_path
                    print(f"➡️ Moved to: {current_path}")
                else:
                    print(f"❌ Error: '{arg}' is not a folder or does not exist.")
            
            elif cmd == "up":
                # os.path.dirname returns the parent directory
                parent_path = os.path.dirname(current_path)
                
                # Prevent moving above the initial working directory (or root)
                if parent_path != current_path:
                    current_path = parent_path
                    print(f"⬆️ Moved up to: {current_path}")
                else:
                    print("🛑 Already at the top level.")

            elif cmd == "read":
                if not arg:
                    print("❌ Error: 'read' command requires a file name.")
                    continue
                
                target = os.path.join(current_path, arg)
                
                if os.path.isfile(target):
                    print(f"\n--- Content of {arg} ---")
                    try:
                        # Use 'r' for text mode reading
                        with open(target, 'r') as f:
                            print(f.read())
                    except Exception as e:
                        print(f"❌ Error reading file: {e}")
                    print("-----------------------------")
                else:
                    print(f"❌ Error: '{arg}' is not a file or does not exist.")

            elif cmd == "create":
                if not arg:
                    print("❌ Error: 'create' command requires a name.")
                    continue
                
                new_item_path = os.path.join(current_path, arg)

                # Option 1: Create a file (default)
                if "." in arg: # Simple check for file extension
                     try:
                        with open(new_item_path, 'w') as f:
                            f.write(f"Created on {datetime.datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
                        print(f"➕ File '{arg}' created successfully.")
                     except Exception as e:
                        print(f"❌ Error creating file: {e}")
                
                # Option 2: Create a directory
                else:
                    try:
                        os.makedirs(new_item_path, exist_ok=True)
                        print(f"➕ Directory '{arg}' created successfully.")
                    except Exception as e:
                        print(f"❌ Error creating directory: {e}")

            else:
                print(f"❓ Unknown command: '{cmd}'. Try: list, open, up, read, create, exit.")

        except Exception as e:
            # General error handling to prevent the program from crashing
            print(f"\n🛑 An unexpected error occurred: {e}")
            # print("Continuing...") # Optional debug line

# --- Execute ---

if __name__ == "__main__":
    file_explorer()