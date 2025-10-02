# File Handling Challenges in Python

# 1. File Read & Write Challenge 🖋️
# This part reads content from 'input.txt', modifies it, and writes to 'output.txt'.

def file_read_write():
    try:
        with open("input.txt", "r") as infile:
            content = infile.read()

        modified_content = content.upper()

        with open("output.txt", "w") as outfile:
            outfile.write(modified_content)

        print("File has been read and modified successfully! Check 'output.txt'.")

    except FileNotFoundError:
        print("Error: 'input.txt' was not found.")


# 2. Error Handling Lab 🧪
# This part asks user for a filename and handles errors gracefully.

def error_handling_lab():
    filename = input("Enter the filename to read: ")

    try:
        with open(filename, "r") as file:
            content = file.read()
            print("\nFile content:\n")
            print(content)
    except FileNotFoundError:
        print("Error: File not found. Please check the filename and try again.")
    except PermissionError:
        print("Error: You don’t have permission to read this file.")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")


# Run both functions for demonstration
if __name__ == "__main__":
    print("Running File Read & Write Challenge...")
    file_read_write()

    print("\nRunning Error Handling Lab...")
    error_handling_lab()
