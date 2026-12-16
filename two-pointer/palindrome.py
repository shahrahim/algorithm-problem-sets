"""
Problem: Check Whether a String is a Palindrome

Description

Given a string s, return True if it is a palindrome, or False otherwise.
A string is a palindrome if it reads the same forward and backward. For this basic version of the problem, comparisons are exact (case-sensitive, and spaces/punctuation count as normal characters).

Examples

• Example 1:
	• Input: s = "racecar"
	• Output: True
• Example 2:
	• Input: s = "hello"
	• Output: False
• Example 3:
	• Input: s = "Racecar"
	• Output: False (Case-sensitive: 'R' != 'r')
• Example 4:
	• Input: s = ""
	• Output: True (An empty string reads the same forward and backward)

Constraints

• 0 ≤ len(s) ≤ 10⁵
• s consists of printable ASCII characters.
• Target Complexity: O(n) time and O(1) extra space (using Two Pointers rather than slicing s[::-1]).

"""

def is_palindrome(s: str) -> bool:
    left, right = 0, len(s) - 1

    while left < right:
        if s[left] != s[right]:
            return False

        left += 1
        right -= 1

    return True
 

def run_tests():
    test_cases = [
        ("racecar", True, "Odd-length palindrome"),
        ("abba", True, "Even-length palindrome"),
        ("hello", False, "Non-palindrome"),
        ("Racecar", False, "Case-sensitive mismatch"),
        ("a", True, "Single character"),
        ("", True, "Empty string"),
        ("madam ", False, "Trailing space mismatch"),
        ("12321", True, "Numeric string palindrome"),
    ]

    passed = 0
    for i, (s, expected, desc) in enumerate(test_cases, 1):
        result = is_palindrome(s)
        if result == expected:
            print(f"✅ Test {i} passed ({desc})")
            passed += 1
        else:
            print(f"❌ Test {i} failed ({desc}): input={s!r}, expected={expected}, got={result}")

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
