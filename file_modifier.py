# file_modifier.py

def modify_content(content):
    """
    Modify the content of the file.
    (For this demo, we'll convert text to uppercase.)
    You can change this function to do other transformations.
    """
    return content.upper()


def main():
    try:
        # Ask the user for the input filename
        input_file = input("Enter the filename to read: ")

        # Try opening and reading the file
        with open(input_file, "r") as f:
            content = f.read()

        # Modify the content
        modified_content = modify_content(content)

        # Create the output file
        output_file = "modified_" + input_file
        with open(output_file, "w") as f:
            f.write(modified_content)

        print(f"File has been modified and saved as '{output_file}'.")

    except FileNotFoundError:
        print("Error: The file does not exist. Please check the filename.")
    except PermissionError:
        print("Error: Permission denied. Cannot read the file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


if __name__ == "__main__":
    main()
