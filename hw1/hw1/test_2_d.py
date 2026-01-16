def generate_test_cases():
    accepted_cases = []
    rejected_cases = []

    
    # Length 2n (even lengths starting from 2)
    accepted_cases.extend([
        "11",      # 2*1
        "1111",    # 2*2
        "111111",  # 2*3
        "11111111", # 2*4
        "1111111111", # 2*5
        "111111111111", # 2*6
    ])
    
    # Length 3n (lengths divisible by 3 starting from 3)
    accepted_cases.extend([
        "111",     # 3*1
        "111111",  # 3*2
        "111111111", # 3*3
        "111111111111", # 3*4
        "111111111111111", # 3*5
    ])
    
    # Generate rejected cases
    
    rejected_cases.extend(["", "1"])
    
    # Strings containing 0
    rejected_cases.extend([
        "0", "01", "10", "101", "110", "1010", "1100",
        "011", "0011", "1001", "11001", "101010"
    ])
    
    # Strings of 1's with length not 2n or 3n
    rejected_cases.extend([
        "11111",   # 5 (not 2n or 3n)
        "1111111", # 7 (not 2n or 3n)
        "1111111111", # 10 (not 2n or 3n)
        "11111111111", # 11 (not 2n or 3n)
        "1111111111111", # 13 (not 2n or 3n)
        "11111111111111", # 14 (not 2n or 3n)
        "1111111111111111", # 16 (not 2n or 3n)
    ])
    
    # More complex cases with 1's but wrong length
    rejected_cases.extend([
        "1" * 17,  # 17 (prime, not 2n or 3n)
        "1" * 19,  # 19 (prime, not 2n or 3n)
        "1" * 22,  # 22 (not 2n or 3n)
        "1" * 23,  # 23 (prime, not 2n or 3n)
        "1" * 25,  # 25 (5^2, not 2n or 3n)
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

def save_test_cases(filename="test_cases_2_d.txt"):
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