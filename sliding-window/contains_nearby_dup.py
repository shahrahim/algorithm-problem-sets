"""
Difficulty: Easy
Problem Statement:
Given an integer array nums and an integer k, 
return True if there are two distinct indices i and j in the array such that nums[i] == nums[j] and abs(i - j) <= k. 
Otherwise, return False.
Examples:
• Example 1:
	• Input: nums = [1, 2, 3, 1], k = 3
	• Output: True
	• Explanation: nums[0] == nums[3] == 1, and abs(0 - 3) = 3 <= 3.
• Example 2:
	• Input: nums = [1, 0, 1, 1], k = 1
	• Output: True
	• Explanation: nums[2] == nums[3] == 1, and abs(2 - 3) = 1 <= 1.
• Example 3:
	• Input: nums = [1, 2, 3, 1, 2, 3], k = 2
	• Output: False
	• Explanation: The closest equal elements are at distance 3, which is greater than k = 2.
Constraints:
• 1 <= len(nums) <= 10^5
• -10^9 <= nums[i] <= 10^9
• 0 <= k <= 10^5
• Target Complexity: O(n) time, O(min(n, k)) space.
"""

from collections import deque


def contains_nearby_duplicate(nums: list[int], k: int) -> bool:
    lookup = set()
    left = 0

    for right in range(len(nums)):

        if right - left > k:
            lookup.remove(nums[left])
            left += 1

        if nums[right] in lookup:
            return True

        lookup.add(nums[right])

    return False


def run_tests():
    test_cases = [
        # (nums, k, expected, description)
        ([1, 2, 3, 1], 3, True, "Example 1: duplicate at exact distance k"),
        ([1, 0, 1, 1], 1, True, "Example 2: adjacent duplicates (k=1)"),
        ([1, 2, 3, 1, 2, 3], 2, False, "Example 3: duplicates exist, but distance > k"),
        ([99, 99], 2, True, "Duplicate within array shorter than k+1"),
        ([1, 2, 3, 4, 5], 3, False, "All unique elements"),
        ([1, 1], 0, False, "Edge case: k == 0 (distinct indices impossible)"),
        ([1], 1, False, "Edge case: single element"),
        ([], 3, False, "Edge case: empty array"),
    ]

    passed = 0
    for i, (nums, k, expected, desc) in enumerate(test_cases, 1):
        actual = contains_nearby_duplicate(nums, k)
        if actual == expected:
            print(f"[PASS] Test {i}: {desc}")
            passed += 1
        else:
            print(f"[FAIL] Test {i}: {desc} | Expected {expected}, got {actual}")

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
