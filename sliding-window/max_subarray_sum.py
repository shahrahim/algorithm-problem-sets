"""
Problem Statement:
Given an array of integers nums and a positive integer k, find the maximum sum of any contiguous subarray of size k.
If k is larger than the length of nums or k <= 0, return 0.
Examples:
• Example 1:
	• Input: nums = [2, 1, 5, 1, 3, 2], k = 3
	• Output: 9
	• Explanation: Subarray with maximum sum is [5, 1, 3] -> 5 + 1 + 3 = 9.
• Example 2:
	• Input: nums = [2, 3, 4, 1, 5], k = 2
	• Output: 7
	• Explanation: Subarray with maximum sum is [3, 4] -> 3 + 4 = 7.
• Example 3 (Negative numbers):
	• Input: nums = [-4, -2, -1, -5], k = 2
	• Output: -3
	• Explanation: Subarray [-2, -1] has the largest sum (-3). (Watch out: initialize max_sum to float("-inf"), not 0!)
Constraints:
• 1 <= len(nums) <= 10^5
• -10^4 <= nums[i] <= 10^4
• Target Complexity: O(n) time, O(1) auxiliary space.
"""

def max_subarray_sum_k(nums: list[int], k: int) -> int:

    max_sum = float('-inf')
    running_sum = 0
    left = 0

    for right in range(len(nums)):
        running_sum += nums[right]

        if right - left + 1 == k:
            max_sum = max(max_sum, running_sum)
            running_sum -= nums[left]
            left += 1

    return 0  if max_sum == float('-inf') else max_sum



def run_tests():
    test_cases = [
        # (nums, k, expected, description)
        ([2, 1, 5, 1, 3, 2], 3, 9, "Standard positive array (k=3)"),
        ([2, 3, 4, 1, 5], 2, 7, "Standard positive array (k=2)"),
        ([-4, -2, -1, -5], 2, -3, "All negative numbers"),
        ([-1, 5, -2, 8, -3], 3, 11, "Mixed positive and negative ([5, -2, 8])"),
        ([7], 1, 7, "Single element window (k=1)"),
        ([4, 2, 9, 1], 1, 9, "k=1 finds max single element"),
        ([1, 2, 3, 4], 4, 10, "Window size equals array length"),
        ([1, 2], 3, 0, "Edge case: k > len(nums)"),
        ([], 2, 0, "Edge case: empty array"),
        ([1, 2, 3], 0, 0, "Edge case: k == 0"),
    ]

    passed = 0
    for i, (nums, k, expected, desc) in enumerate(test_cases, 1):
        actual = max_subarray_sum_k(nums, k)
        if actual == expected:
            print(f"[PASS] Test {i}: {desc}")
            passed += 1
        else:
            print(f"[FAIL] Test {i}: {desc} | Expected {expected}, got {actual}")

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
