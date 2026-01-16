def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases (no substring "10110")
    
    # Empty string is not allowed
    
    # Single characters
    accepted_cases.extend(["0", "1"])
    
    # All zeros
    accepted_cases.extend(["00", "000", "0000", "00000", "000000"])
    
    # All ones
    accepted_cases.extend(["11", "111", "1111", "11111", "111111"])
    
    # Strings that could contain parts of "10110" but not the whole thing
    accepted_cases.extend([
        "10", "101", "1011", "0110", "110", "011",
        "100", "1000", "1001", "10011", "1010", "10100", "10111",
        "010", "0100", "0101", "01010", "0111", "01100", "01101",
        "1100", "1101", "11011", "1110", "11101", "11100"
    ])
    
    # Complex patterns that avoid "10110"
    accepted_cases.extend([
        "10101", "101010", "101011", "101001", "101000",
        "01010", "010101", "010100", "010110", "010111",
        "11010", "110101", "110100", "110110", "110111",
        "101101", "101100", "101111", "1010101", "1010100"
    ])
    
    # Generate rejected cases (contain substring "10110")
    
    # Exact match
    rejected_cases.extend(["10110"])
    
    # With prefix
    rejected_cases.extend([
        "010110", "101010", "110110", "0010110", "0101100",
        "1011010", "1101100", "1110110", "00010110", "00101100"
    ])
    
    # With suffix
    rejected_cases.extend([
        "101100", "101101", "1011000", "1011001", "1011010",
        "1011011", "10110000", "10110001", "10110010", "10110011"
    ])
    
    # With both prefix and suffix
    rejected_cases.extend([
        "0101100", "0101101", "1101100", "1101101", "001011001",
        "10110110", "10110010", "01011010", "11011010", "001011010"
    ])
    
    # Multiple occurrences
    rejected_cases.extend([
        "10110110", "10110010110", "01011010110", "1011010110",
        "101101011010", "101100101100", "010110010110"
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

def save_test_cases(filename="test_cases_2_b.txt"):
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