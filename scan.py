import os

def generate_markdown_tree(dir_path, prefix=""):
    """Recursively builds a string of the folder hierarchy."""
    markdown_text = ""
    
    # Get all items, ignoring hidden files (optional)
    try:
        items = sorted([i for i in os.listdir(dir_path) if not i.startswith('.')])
    except PermissionError:
        return ""

    for index, item in enumerate(items):
        path = os.path.join(dir_path, item)
        is_last = index == len(items) - 1
        
        # Add the item to the list
        markdown_text += f"{prefix}- {item}\n"
        
        # If it's a directory, dive deeper
        if os.path.isdir(path):
            markdown_text += generate_markdown_tree(path, prefix + "  ")
            
    return markdown_text

def save_to_file(content, filename="structure.md"):
    with open(filename, "w", encoding="utf-8") as f:
        f.write("# Project Hierarchy\n\n")
        f.write(content)
    print(f"Successfully saved hierarchy to {filename}")

if __name__ == "__main__":
    # Set the directory you want to scan here
    target_directory = "." 
    tree_content = generate_markdown_tree(target_directory)
    save_to_file(tree_content)
