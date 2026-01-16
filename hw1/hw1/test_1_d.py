def generate_test_cases():
    accepted_cases = []
    rejected_cases = []
    
    # Generate accepted cases (no two consecutive zeros)
    
    # Empty string
    accepted_cases.append("")
    
    # Single character
    accepted_cases.extend(["0", "1"])
    
    # Strings with no zeros
    accepted_cases.extend(["1", "11", "111", "1111", "11111", "111111"])
    
    # Strings with single zeros separated by ones
    accepted_cases.extend([
        "01", "10", "101", "110", "011", "1010", "0101", "10101",
        "01010", "101010", "010101", "1010101", "0101010", "10101010"
    ])
    
    # More complex patterns with single zeros
    accepted_cases.extend([
        "11011", "101101", "1101101", "10110101", "110110101",
        "10101101", "110101101", "101101011", "1101101011"
    ])
    
    # Generate rejected cases (contain two consecutive zeros)
    
    # Simple cases with "00"
    rejected_cases.extend(["00", "000", "0000", "00000", "000000"])
    
    # Cases with "00" at the beginning
    rejected_cases.extend([
        "001", "0001", "00001", "000001",
        "0011", "00011", "000011", "0000011",
        "00111", "000111", "0000111", "00000111"
    ])
    
    # Cases with "00" at the end
    rejected_cases.extend([
        "100", "1000", "10000", "100000",
        "1100", "11000", "110000", "1100000",
        "11100", "111000", "1110000", "11100000"
    ])
    
    # Cases with "00" in the middle
    rejected_cases.extend([
        "1001", "10001", "100001", "1000001",
        "11001", "110001", "1100001", "11000001",
        "101001", "1010001", "10100001", "101000001"
    ])
    
    # Complex cases with multiple "00" substrings
    rejected_cases.extend([
        "100100", "1001001", "10010010", "100100100",
        "001100", "0011001", "00110011", "001100110",
        "1001100", "10011001", "100110011", "1001100110"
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

def save_test_cases(filename="test_cases_d.txt"):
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