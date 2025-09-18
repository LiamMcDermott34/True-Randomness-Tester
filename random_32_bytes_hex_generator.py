import os

num_lines = 1000

def generate_random_32_bytes_hex():
    # Generate 32 bytes of random data
    random_bytes = os.urandom(32)
    
    # Convert to hexadecimal
    hex_string = random_bytes.hex()
    return hex_string

def generate_hex_file(filename, num_lines):
    with open(filename, "w") as file:
        for _ in range(num_lines):
            hex_line = generate_random_32_bytes_hex()
            file.write(hex_line + "\n")
    print(f"{num_lines} lines of random 32-byte hex written to {filename}")

if __name__ == "__main__":
    output_file = "random_hex.txt"
    generate_hex_file(output_file, num_lines)
