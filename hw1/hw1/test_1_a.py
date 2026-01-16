import random

def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases (at least 3 zeros and at least 2 ones)
    
    # Exactly 3 zeros and 2 ones
    accepted_cases.extend([
        "00011", "00101", "00110", "01001", "01010",
        "01100", "10001", "10010", "10100", "11000"
    ])
    
    # More than 3 zeros and exactly 2 ones
    accepted_cases.extend([
        "000011", "000101", "000110", "001001", "001010",
        "001100", "010001", "010010", "010100", "011000",
        "100001", "100010", "100100", "101000", "110000"
    ])
    
    # Exactly 3 zeros and more than 2 ones
    accepted_cases.extend([
        "000111", "001011", "001101", "001110", "010011",
        "010101", "010110", "011001", "011010", "011100",
        "100011", "100101", "100110", "101001", "101010",
        "101100", "110001", "110010", "110100", "111000"
    ])
    
    # More than 3 zeros and more than 2 ones
    accepted_cases.extend([
        "0000111", "0001011", "0001101", "0001110", "0010011",
        "0010101", "0010110", "0011001", "0011010", "0011100",
        "0100011", "0100101", "0100110", "0101001", "0101010",
        "0101100", "0110001", "0110010", "0110100", "0111000",
        "1000011", "1000101", "1000110", "1001001", "1001010",
        "1001100", "1010001", "1010010", "1010100", "1011000",
        "1100001", "1100010", "1100100", "1101000", "1110000"
    ])
    
    # Complex cases
    accepted_cases.extend([
        "010101010", "101010101", "1100110011", "0011001100",
        "010110101", "101101010", "111000111", "000111000",
        "101010100", "010101011"
    ])
    
    # Generate rejected cases (not enough zeros or not enough ones)
    
    # Not enough zeros (less than 3)
    rejected_cases.extend([
        "11", "111", "1111", "11111", "111111",
        "011", "101", "110", "1011", "1101",
        "1110", "0111", "10111", "11011", "11101",
        "11110", "01111", "101111", "110111", "111011",
        "111101", "111110"
    ])
    
    # Not enough ones (less than 2)
    rejected_cases.extend([
        "000", "0000", "00000", "000000", "0000000",
        "1000", "0100", "0010", "0001", "10000",
        "01000", "00100", "00010", "00001", "100000",
        "010000", "001000", "000100", "000010", "000001"
    ])
    
    # Not enough zeros and not enough ones
    rejected_cases.extend([
        "", "0", "1", "00", "01", "10", "11",
        "000", "001", "010", "011", "100", "101", "110", "111",
        "0000", "0001", "0010", "0011", "0100", "0101", "0110", "0111",
        "1000", "1001", "1010", "1011", "1100", "1101", "1110", "1111"
    ])
    
    # Borderline cases
    rejected_cases.extend([
        "0011", "0101", "0110", "1001", "1010", "1100",  # 2 zeros and 2 ones
        "0001", "0010", "0100", "1000",  # 3 zeros and 1 one
        "0111", "1011", "1101", "1110"   # 1 zero and 3 ones
    ])
    
    # Remove duplicates
    accepted_cases = list(set(accepted_cases))
    rejected_cases = list(set(rejected_cases))
    
    # Sort by length and then lexicographically
    accepted_cases.sort(key=lambda x: (len(x), x))
    rejected_cases.sort(key=lambda x: (len(x), x))
    
    return accepted_cases, rejected_cases

def save_test_cases(filename="test_cases.txt"):
    accepted_cases, rejected_cases = generate_test_cases()
    
    with open(filename, 'w', encoding='utf-8') as f:
        # Write accepted cases first
        for test_str in accepted_cases:
            f.write(test_str + "\n")
        
        # Write rejected cases after
        for test_str in rejected_cases:
            f.write(test_str + "\n")
    
    print(f"Test cases saved to {filename}")
    print(f"Total accepted cases: {len(accepted_cases)}")
    print(f"Total rejected cases: {len(rejected_cases)}")
    print(f"Total test cases: {len(accepted_cases) + len(rejected_cases)}")

if __name__ == "__main__":
    save_test_cases()