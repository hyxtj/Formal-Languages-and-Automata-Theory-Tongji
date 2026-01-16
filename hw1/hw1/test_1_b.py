def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases (odd number of 0s and ends with 1)
    
    # Simple cases with 1 zero and ending with 1
    accepted_cases.extend([
        "01", "001", "101", "011", "0001", "1001", "0101", "1101",
        "00001", "10001", "01001", "00101", "00011", "11001", "10101", "10011"
    ])
    
    # Cases with 3 zeros and ending with 1
    accepted_cases.extend([
        "00011", "00101", "01001", "10001", "10101", "11001", "01101", "10110",
        "010101", "101001", "100101", "110011", "1010101", "0101001", "1101001"
    ])
    
    # Cases with more zeros and ending with 1
    accepted_cases.extend([
        "0000001", "1000001", "0100001", "0010001", "0001001", "0000101", "0000011",
        "101010101", "010101011", "1001001001", "1100110011", "0011001101"
    ])
    
    # Complex cases with odd zeros and ending with 1
    accepted_cases.extend([
        "11101", "111101", "1111101", "11111101", "111111101",
        "0101010101", "10101010101", "110011001101", "001100110011"
    ])
    
    # Generate rejected cases (even number of 0s or not ending with 1)
    
    # Even number of 0s but ending with 1
    rejected_cases.extend([
        "11", "111", "1111", "11111", "111111",
        "1011", "1101", "10101", "10011", "110011",
        "00001", "0000001", "100001", "010001", "001001"
    ])
    
    # Odd number of 0s but ending with 0
    rejected_cases.extend([
        "0", "00", "000", "0000", "00000",
        "10", "100", "1000", "10000", "100000",
        "010", "0100", "01000", "010000", "0100000",
        "1010", "10100", "101000", "1010000", "10100000"
    ])
    
    # Even number of 0s and ending with 0
    rejected_cases.extend([
        "", "1", "11", "111", "1111",
        "00", "000", "0000", "00000", "000000",
        "100", "1000", "10000", "100000", "1000000",
        "1100", "11000", "110000", "1100000", "11000000"
    ])
    
    # Special cases
    rejected_cases.extend([
        "0", "00", "000", "0000",  # Only zeros
        "1", "11", "111", "1111",  # Only ones (even zeros - 0 is even)
        "01", "001", "0001", "00001"  # Ends with 1 but has even zeros
    ])
    
    # Remove duplicates
    accepted_cases = list(set(accepted_cases))
    rejected_cases = list(set(rejected_cases))
    
    # Sort by length and then lexicographically
    accepted_cases.sort(key=lambda x: (len(x), x))
    rejected_cases.sort(key=lambda x: (len(x), x))
    
    return accepted_cases, rejected_cases

def save_test_cases(filename="test_cases_b.txt"):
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