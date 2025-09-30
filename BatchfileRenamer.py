import os

def batch_rename(folder, old_ext, new_ext):
    for filename in os.listdir(folder):
        if filename.endswith(old_ext):
            base = os.path.splitext(filename)[0]
            os.rename(os.path.join(folder, filename), os.path.join(folder, base + new_ext))
    print("Files renamed.")

# Example usage
batch_rename('/path/to/folder', '.txt', '.md')
