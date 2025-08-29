def read_and_modify_file():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("\nOriginal content:\n", content)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
        return
    except IOError:
        print(f"Error: The file '{filename}' could not be read.")
        return

    # Modify the content (example: convert to uppercase)
    modified_content = content.upper()

    # Write to a new file
    new_filename = "modified_" + filename
    try:
        with open(new_filename, 'w') as new_file:
            new_file.write(modified_content)
        print(f"\nModified content written to '{new_filename}'")
        print("\nModified content:\n", modified_content)
    except IOError:
        print(f"Error: Could not write to '{new_filename}'.")

# Run the function
read_and_modify_file()
