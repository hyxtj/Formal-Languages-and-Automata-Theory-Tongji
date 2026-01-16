def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases (both counts even or both counts odd)
    
    # Both counts even (including empty string)
    accepted_cases.extend([
        "",  # 0 zeros, 0 ones (both even)
        "00", "11", "0000", "1111", "0011", "1100", "0101", "1010",
        "000011", "001100", "010101", "101010", "110011", "111100",
        "00000011", "00110011", "01010101", "10101010", "11001100"
    ])
    
    # Both counts odd
    accepted_cases.extend([
        "0", "1", "000", "111", "001", "010", "100", "011", "101", "110",
        "00001", "00010", "00100", "01000", "10000", 
        "01111", "10111", "11011", "11101", "11110",
        "0001111", "0010111", "0101011", "1010101", "1101011"
    ])
    
    # Generate rejected cases (one count even, the other odd)
    
    # Even zeros, odd ones
    rejected_cases.extend([
        "1", "11", "111", "1111", "11111",
        "01", "001", "0001", "00001", "000001",
        "011", "0011", "00011", "000011", "0000011",
        "0111", "00111", "000111", "0000111", "00000111"
    ])
    
    # Odd zeros, even ones
    rejected_cases.extend([
        "0", "00", "000", "0000", "00000",
        "10", "100", "1000", "10000", "100000",
        "010", "0100", "01000", "010000", "0100000",
        "1010", "10100", "101000", "1010000", "10100000"
    ])
    
    # Complex cases with one count even, the other odd
    rejected_cases.extend([
        "001", "010", "100",  # 1 one, 2 zeros (odd, even)
        "011", "101", "110",  # 2 ones, 1 zero (even, odd)
        "0001", "0010", "0100", "1000",  # 1 one, 3 zeros (odd, odd) -> accepted
        "0111", "1011", "1101", "1110",  # 3 ones, 1 zero (odd, odd) -> accepted
        "00011", "00101", "01001", "10001",  # 2 ones, 3 zeros (even, odd) -> rejected
        "00111", "01011", "01101", "01110"   # 3 ones, 2 zeros (odd, even) -> rejected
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

def save_test_cases(filename="test_cases_2_a.txt"):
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