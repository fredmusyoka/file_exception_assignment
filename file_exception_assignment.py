# ------------------------------
# File Read & Write Challenge 🖋️
# ------------------------------

try:
    # Open the source file for reading
    with open("input.txt", "r") as source_file:
        content = source_file.read()

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write the modified content to a new file
    with open("output.txt", "w") as new_file:
        new_file.write(modified_content)

    print("File has been successfully read, modified, and saved to output.txt.")

except FileNotFoundError:
    print("Error: 'input.txt' was not found.")
except IOError:
    print("Error: Could not read/write the file.")


# ------------------------------
# Error Handling Lab 🧪
# ------------------------------

filename = input("Enter the filename you want to read: ")

try:
    with open(filename, "r") as file:
        print(f"\nContents of '{filename}':\n")
        print(file.read())
except FileNotFoundError:
    print(f"Error: The file '{filename}' does not exist.")
except IOError:
    print(f"Error: The file '{filename}' cannot be read.")
