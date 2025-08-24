# # question 1
with open('my_first_file.pdf', 'w') as file:
 file.write('Hello, this is my first line.\n')
 file.write('Hello, this is my second line.\n')
 file.write('Hello, this is my third line.\n')
with open('my_first_file.pdf', 'r') as file:
    content = file.read()
    print(content)

# question 2
def read_file():
    filename = input("Enter the filename: ")
    
    try:
        with open(filename, 'r') as file:
            content = file.read()
            print("\nFile content:\n")
            print(content)
    except FileNotFoundError:
        print(f"Error: The file '{filename}' does not exist.")
    except PermissionError:
        print(f"Error: Permission denied to read the file '{filename}'.")
    except IOError as e:
        print(f"Error: An I/O error occurred while reading '{filename}': {e}")

if __name__ == "__main__":
    read_file()
