"""
Problem Statement:
Given a string s, find the length of the longest contiguous substring without duplicate characters.
Examples:
• Example 1:
	• Input: s = "abcabcbb"
	• Output: 3
	• Explanation: The answer is "abc", with a length of 3.
• Example 2:
	• Input: s = "bbbbb"
	• Output: 1
	• Explanation: The answer is "b", with a length of 1.
• Example 3:
	• Input: s = "pwwkew"
	• Output: 3
	• Explanation: The answer is "wke", with a length of 3. Note that "pwke" is a subsequence, not a contiguous substring.
Constraints:
• 0 <= len(s) <= 5 * 10^4
• s consists of English letters, digits, symbols, and spaces.
• Target Complexity: O(n) time, O(min(n, alphabet_size)) space.
"""

from collections import defaultdict


def length_of_longest_substring(s: str) -> int:
    freq = defaultdict()
    left = 0

    for right in range(len(s)):
        freq.update(s[right])

        





def run_tests():
    test_cases = [
        # (s, expected, description)
        ("abcabcbb", 3, "Example 1: standard repeating pattern ('abc')"),
        ("bbbbb", 1, "Example 2: all identical characters"),
        ("pwwkew", 3, "Example 3: duplicate forces left jump past earlier chars ('wke')"),
        ("", 0, "Edge case: empty string"),
        (" ", 1, "Edge case: single space character"),
        ("au", 2, "Two distinct characters"),
        ("dvdf", 3, "Overlapping candidate ('vdf' after 'dv')"),
        ("tmmzuxt", 5, "Duplicate outside active window ('mzuxt')"),
        ("abcdefg", 7, "All unique characters"),
        ("a!b@c#a!", 6, "Symbols and punctuation ('!b@c#a')"),
    ]

    passed = 0
    for i, (s, expected, desc) in enumerate(test_cases, 1):
        actual = length_of_longest_substring(s)
        if actual == expected:
            print(f"[PASS] Test {i}: {desc}")
            passed += 1
        else:
            print(f"[FAIL] Test {i}: {desc} | Expected {expected}, got {actual}")

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
