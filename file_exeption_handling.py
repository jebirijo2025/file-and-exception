# File Handling & Exception Handling Example

def read_and_write_file(input_file, output_file):
    try:
        # Try opening the input file
        with open(input_file, 'r') as f:
            lines = f.readlines()

        # Modify content: uppercase and add line numbers
        modified_lines = []
        for index, line in enumerate(lines, start=1):
            modified_lines.append(f"{index}: {line.strip().upper()}\n")

        # Write to new output file
        with open(output_file, 'w') as f:
            f.writelines(modified_lines)

        print(f"✅ File read from '{input_file}' and modified content saved to '{output_file}'")

    except FileNotFoundError:
        print("⚠ Error: The file you are trying to read does not exist.")
    except Exception as e:
        print(f"⚠ An unexpected error occurred: {e}")


# --- Fixed example usage ---
read_and_write_file("input.txt", "output.txt")