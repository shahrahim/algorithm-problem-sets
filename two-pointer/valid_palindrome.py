"""
Problem: Valid Palindrome

Given a string s, return True if it reads the same forward and backward after ignoring letter case and skipping all non-alphanumeric characters (spaces, punctuation, and symbols). Letters (a-z, A-Z) and digits (0-9) are both kept.

Examples

• Input: s = "Madam, I'm Adam!" → Output: True
• Input: s = "No 'x' in 99 Nixon?" → Output: True
• Input: s = "1a2" → Output: False
• Input: s = "--- @#$! ---" → Output: True

Constraints

• 1 <= len(s) <= 2 * 10^5
• Target Complexity: O(n) time, O(1) extra space

"""

def is_valid_palindrome(s: str) -> bool:
    # TODO: Implement using left and right pointers
    left, right = 0, len(s) - 1
    while left < right:
        if not s[left].isalnum():
            left += 1
        elif not s[right].isalnum():
            right -= 1
        elif s[left].lower() != s[right].lower():
            return False
        else:
            left += 1
            right -= 1
        
    return True


def run_tests():
    test_cases = [
        ("Madam, I'm Adam!", True),
        ("1a2", False),
        ("No 'x' in 99 Nixon?", True),
        ("--- @#$! ---", True),
        ("0P", False),
        ("A1b2B1a", True),
        ("Was it a car or a cat I saw?", True),
        ("hello, world!", False),
    ]

    for i, (s, expected) in enumerate(test_cases, 1):
        result = is_valid_palindrome(s)
        assert result == expected, f"Test {i} failed: input={s!r}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")


if __name__ == "__main__":
    run_tests()
