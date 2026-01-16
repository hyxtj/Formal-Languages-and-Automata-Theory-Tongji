def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases (no substring "01" - strings of the form 0*1*)
    
    # All zeros
    accepted_cases.extend([
        "", "0", "00", "000", "0000", "00000", "000000"
    ])
    
    # All ones
    accepted_cases.extend([
        "1", "11", "111", "1111", "11111", "111111"
    ])
    
    # Zeros followed by ones (no "01" substring)
    accepted_cases.extend([
        "01", "001", "0001", "00001", "000001",
        "011", "0011", "00011", "000011", "0000011",
        "0111", "00111", "000111", "0000111", "00000111",
        "01111", "001111", "0001111", "00001111", "000001111"
    ])
    
    # Generate rejected cases (contain substring "01")
    
    # Simple cases with "01"
    rejected_cases.extend([
        "01", "001", "0001", "00001", "000001"
    ])
    
    # Cases with "01" in the middle
    rejected_cases.extend([
        "101", "1001", "10001", "100001",
        "010", "0100", "01000", "010000",
        "0010", "00100", "001000", "0010000",
        "00010", "000100", "0001000", "00010000"
    ])
    
    # Complex cases with multiple "01" substrings
    rejected_cases.extend([
        "0101", "00101", "01001", "01010",
        "10101", "100101", "101001", "101010",
        "010101", "0010101", "0101001", "0101010",
        "1010101", "10010101", "10101001", "10101010"
    ])
    
    # Cases where "01" appears after other patterns
    rejected_cases.extend([
        "1101", "11101", "111101", "1111101",
        "10011", "100111", "1001111", "10011111",
        "110011", "1100111", "11001111", "110011111"
    ])
    
    # Remove duplicates and ensure no accepted cases are in rejected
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

def save_test_cases(filename="test_cases_c.txt"):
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