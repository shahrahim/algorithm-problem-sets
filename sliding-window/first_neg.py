"""
Problem Write-Up: First Negative Number in Every Window of Size k

Problem Statement:
Given an array of integers nums and a positive integer k, return a list containing the first negative integer in every contiguous subarray (window) of size k.
If a window does not contain any negative integer, append 0 for that window. If k <= 0 or k > len(nums), return an empty list [].
Examples:  q = -8 <- 
• Example 1:             l
	• Input: nums = [-8, 2, 3, -6, 10], k = 2
                            r
	• Output: [-8, 0, -6, -6]
	• Explanation:
		• Window [-8, 2] -> first negative is -8
		• Window `` -> no negative -> 0
		• Window [3, -6] -> first negative is -6
		• Window [-6, 10] -> first negative is -6
• Example 2:
	• Input: nums = [12, -1, -7, 8, -15, 30, 16, 28], k = 3
	• Output: [-1, -1, -7, -15, -15, 0]
	• Explanation:
		• [12, -1, -7] -> -1
		• [-1, -7, 8] -> -1
		• [-7, 8, -15] -> -7
		• [8, -15, 30] -> -15
		• [-15, 30, 16] -> -15
		• [30, 16, 28] -> 0
Constraints:
• 0 <= len(nums) <= 10^5
• -10^4 <= nums[i] <= 10^4
• Target Complexity: O(n) time, O(k) auxiliary space.
"""

from collections import deque


def first_negative_in_window(nums: list[int], k: int) -> list[int]:
    negatives = []
    left = 0
    q = deque()

    for right in range(len(nums)):

        if nums[right] < 0:
            q.append(right)

        if right - left + 1 == k:
            if q:
                negatives.append(nums[q[0]])
            else:
                negatives.append(0)

            if q and q[0] == left:
                q.popleft()

            left += 1

    return negatives

                


def run_tests():
    test_cases = [
        # (nums, k, expected, description)
        ([-8, 2, 3, -6, 10], 2, [-8, 0, -6, -6], "Example 1: mixed positives and negatives (k=2)"),
        ([12, -1, -7, 8, -15, 30, 16, 28], 3, [-1, -1, -7, -15, -15, 0], "Example 2: standard (k=3)"),
        ([-1, -2, -3, -4], 2, [-1, -2, -3], "All negative numbers"),
        ([1, 2, 3, 4], 2, [0, 0, 0], "All positive numbers"),
        ([0, -5, 0, 0], 2, [-5, -5, 0], "Zeros are not negative (0 -> 0)"),
        ([-3, 4, -2], 1, [-3, 0, -2], "Single element window (k=1)"),
        ([5, -9, 2], 3, [-9], "Window size equals array length"),
        ([1, -2], 3, [], "Edge case: k > len(nums)"),
        ([], 2, [], "Edge case: empty array"),
        ([-1, -2], 0, [], "Edge case: k == 0"),
    ]

    passed = 0
    for i, (nums, k, expected, desc) in enumerate(test_cases, 1):
        actual = first_negative_in_window(nums, k)
        if actual == expected:
            print(f"[PASS] Test {i}: {desc}")
            passed += 1
        else:
            print(f"[FAIL] Test {i}: {desc} | Expected {expected}, got {actual}")

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
