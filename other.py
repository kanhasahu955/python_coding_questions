# file store and retrive
# A dictionary to store files
file_storage = {}

# Function to store a file
def store_file(file_id, file_name, content):
    """
    Store a file with an ID, name, and content.
    """
    file_storage[file_id] = {
        "name": file_name,
        "content": content
    }

# Function to retrieve a file
def retrieve_file(file_id):
    """
    Retrieve a file by its ID.
    """
    file = file_storage.get(file_id)
    if file:
        print(f"File Name: {file['name']}")
        print(f"Content: {file['content']}")
    else:
        print("File not found.")

# Store 5 files
store_file(1, "file1.txt", "This is the content of file 1")
store_file(2, "file2.txt", "This is the content of file 2")
store_file(3, "file3.txt", "This is the content of file 3")
store_file(4, "file4.txt", "This is the content of file 4")
store_file(5, "file5.txt", "This is the content of file 5")

# Retrieve files
print("\nRetrieving file 3:")
retrieve_file(3)

print("\nRetrieving file 1:")
retrieve_file(1)


# File Crud
import os  # Needed for deleting files

# 1️⃣ Create a file
def create_file(file_name, content):
    with open(file_name, "w") as file:  # 'w' mode creates a file or overwrites if exists
        file.write(content)
    print(f"File '{file_name}' created successfully.")

# 2️⃣ Update a file (append new content)
def update_file(file_name, new_content):
    with open(file_name, "a") as file:  # 'a' mode appends to the file
        file.write(new_content)
    print(f"File '{file_name}' updated successfully.")

# 3️⃣ Read a file
def read_file(file_name):
    if os.path.exists(file_name):
        with open(file_name, "r") as file:
            content = file.read()
        print(f"Content of '{file_name}':\n{content}")
    else:
        print(f"File '{file_name}' does not exist.")

# 4️⃣ Delete a file
def delete_file(file_name):
    if os.path.exists(file_name):
        os.remove(file_name)
        print(f"File '{file_name}' deleted successfully.")
    else:
        print(f"File '{file_name}' does not exist.")

# -------------------------
# Example usage
file_name = "example.txt"

# Create a file
create_file(file_name, "Hello, this is the first line.\n")

# Update the file
update_file(file_name, "This is a new line added.\n")

# Read the file
read_file(file_name)

# Delete the file
delete_file(file_name)
