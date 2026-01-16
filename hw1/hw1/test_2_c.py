def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases
    
    # Empty string (length 0 is even, but doesn't end with 1 - no violation)
    accepted_cases.append("")
    
    # Ends with 1 and length is even
    accepted_cases.extend([
        "11", "01", "101", "1111", "0011", "0101", "1001", "1101",
        "000011", "001101", "010101", "101001", "110011", "111101"
    ])
    
    # Ends with 0 and length is odd
    accepted_cases.extend([
        "0", "10", "000", "010", "100", "110", "0000", "0010", "0100", "0110",
        "1000", "1010", "1100", "1110", "00000", "00010", "00100", "00110",
        "01000", "01010", "01100", "01110", "10000", "10010", "10100", "10110",
        "11000", "11010", "11100", "11110"
    ])
    
    # Complex accepted cases
    accepted_cases.extend([
        "101010", "010101", "110011", "001100", "1010101", "0101010",
        "1110001", "0001111", "10101010", "01010101"
    ])
    
    # Generate rejected cases
    
    # Ends with 1 but length is odd
    rejected_cases.extend([
        "1", "001", "011", "101", "111", "0001", "0011", "0101", "0111",
        "1001", "1011", "1101", "1111", "00001", "00011", "00101", "00111",
        "01001", "01011", "01101", "01111", "10001", "10011", "10101", "10111",
        "11001", "11011", "11101", "11111"
    ])
    
    # Ends with 0 but length is even
    rejected_cases.extend([
        "00", "0000", "0100", "1000", "1100", "000000", "001000", "010000",
        "011000", "100000", "101000", "110000", "111000", "0000000", "0001000",
        "0010000", "0011000", "0100000", "0101000", "0110000", "0111000",
        "1000000", "1001000", "1010000", "1011000", "1100000", "1101000",
        "1110000", "1111000"
    ])
    
    # Complex rejected cases
    rejected_cases.extend([
        "1010100", "0101010", "1100110", "0011000", "10101010", "01010100",
        "1110000", "0001110", "101010100", "010101010"
    ])
    
    # Remove duplicates
    accepted_cases = list(set(accepted_cases))
    rejected_cases = list(set(rejected_cases))
    
    # Remove any case that appears in both lists
    common = set(accepted_cases) & set(rejected_cases)
    accepted_cases = [c for c in accepted_cases if c not in common]
    rejected_cases = [c for c in rejected_cases if c not in common]
    
    # Sort by length and then lexicographically
    accepted_cases.sort(key=lambda x: (len(x), x))
    rejected_cases.sort(key=lambda x: (len(x), x))
    
    return accepted_cases, rejected_cases

def save_test_cases(filename="test_cases_2_c.txt"):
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