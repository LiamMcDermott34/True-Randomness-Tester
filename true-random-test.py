import math
from collections import Counter

def hex_to_bits(hex_string):
    """Convert a hex string to a string of bits."""
    scale = 16  # hex
    num_of_bits = len(hex_string) * 4
    return bin(int(hex_string, scale))[2:].zfill(num_of_bits)

def calculate_entropy(bits):
    """Calculate Shannon entropy of a bit string."""
    counts = Counter(bits)
    total = len(bits)
    entropy = 0
    for count in counts.values():
        p = count / total
        entropy -= p * math.log2(p)
    return entropy

def chi_square_uniformity(bits, block_size=8):
    """Chi-square test for uniformity of blocks of bits."""
    # Split bits into blocks (default 1 byte each)
    blocks = [bits[i:i+block_size] for i in range(0, len(bits), block_size)]
    counts = Counter(blocks)
    expected = len(blocks) / (2**block_size)
    chi2 = sum((count - expected)**2 / expected for count in counts.values())
    return chi2

def autocorrelation_test(bits, lag=1):
    """Test for independence using simple autocorrelation."""
    n = len(bits)
    matches = sum(bits[i] == bits[i+lag] for i in range(n - lag))
    return matches / (n - lag)  # Should be ~0.5 for random bits

def find_repeats(filename):
    with open(filename, "r") as file:
        lines = [line.strip() for line in file if line.strip()]
    
    counts = Counter(lines)
    
    # Only show lines that appear more than once
    repeats = {line: count for line, count in counts.items() if count > 1}
    
    if not repeats:
        print("No repeated sequences found.")
    else:
        print("Repeated sequences found:\n")
        for line, count in repeats.items():
            print(f"{line[:16]}...{line[-16:]}  |  Count: {count}")

# Pattern detection
def analyze_file(file_path):
    total_bits = ""
    repeated_sequences_counter = Counter()
    
    with open(file_path, "r") as f:
        for line in f:
            line = line.strip()
            if len(line) != 64:  # 32 bytes in hex = 64 hex digits
                print(f"Skipping invalid line: {line}")
                continue
            bits = hex_to_bits(line)
            total_bits += bits
            
            # Count 16-bit sequences for pattern detection
            for i in range(0, len(bits)-16):
                repeated_sequences_counter[bits[i:i+16]] += 1

    print(f"Total bits analyzed: {len(total_bits)}")

    # Entropy
    entropy = calculate_entropy(total_bits)
    print(f"Shannon entropy: {entropy:.4f} bits per bit (max=1)")

    # Uniformity
    chi2 = chi_square_uniformity(total_bits)
    print(f"Chi-square uniformity statistic: {chi2:.2f}")

    # Independence (autocorrelation)
    autocorr = autocorrelation_test(total_bits)
    print(f"Autocorrelation (lag=1): {autocorr:.4f} (ideal ~0.5)")

    print("\nInterpretation:")
    print("Entropy: " + str(entropy))    
    print("Autocorrelation: " + str(autocorr))
    print("Chi-square: " + str(chi2))
    print("Repeated sequences: ")
    find_repeats("random_hex.txt")



# Example usage
if __name__ == "__main__":
    analyze_file("random_hex.txt")
