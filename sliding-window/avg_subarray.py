"""
Problem Statement:
Given an array of integers nums and a positive integer k, 
return a list of floating-point numbers representing the average of every contiguous subarray of size k.
If k <= 0 or k > len(nums), return an empty list [].
Examples:
• Example 1:
	• Input: nums = [1, 3, 2, 6, -1, 4, 1, 8, 2], k = 5
	• Output: [2.2, 2.8, 2.4, 3.6, 2.8]
	• Explanation:
		• Subarray [1, 3, 2, 6, -1] -> (1+3+2+6-1) / 5 = 2.2
		• Subarray [3, 2, 6, -1, 4] -> (3+2+6-1+4) / 5 = 2.8
		• Subarray [2, 6, -1, 4, 1] -> (2+6-1+4+1) / 5 = 2.4
		• Subarray [6, -1, 4, 1, 8] -> (6-1+4+1+8) / 5 = 3.6
		• Subarray [-1, 4, 1, 8, 2] -> (-1+4+1+8+2) / 5 = 2.8
• Example 2:
	• Input: nums = [2, 4, 6, 8], k = 2
	• Output: [3.0, 5.0, 7.0]
Constraints:
• 0 <= len(nums) <= 10^5
• -10^4 <= nums[i] <= 10^4
• Target Complexity: O(n) time, O(1) auxiliary space (excluding the output list).

"""

def find_averages_of_subarrays(nums: list[int], k: int) -> list[float]:
    running_sum = 0.0
    averages = []
    left = 0

    for right in range(len(nums)):
        running_sum += nums[right]

        if right - left + 1 == k:
            averages.append(running_sum / k)
            running_sum -= nums[left]
            left += 1

    return averages


def run_tests():
    test_cases = [
        # (nums, k, expected, description)
        ([1, 3, 2, 6, -1, 4, 1, 8, 2], 5, [2.2, 2.8, 2.4, 3.6, 2.8], "Standard mixed array (k=5)"),
        ([2, 4, 6, 8], 2, [3.0, 5.0, 7.0], "Increasing integers (k=2)"),
        ([-4, -2, -6, -8], 2, [-3.0, -4.0, -7.0], "All negative numbers"),
        ([5, 10, 15], 1, [5.0, 10.0, 15.0], "Single element window (k=1)"),
        ([1, 2, 3], 3, [2.0], "Window size equals array length"),
        ([1, 2], 3, [], "Edge case: k > len(nums)"),
        ([], 2, [], "Edge case: empty array"),
        ([1, 2, 3], 0, [], "Edge case: k == 0"),
    ]

    passed = 0
    for i, (nums, k, expected, desc) in enumerate(test_cases, 1):
        actual = find_averages_of_subarrays(nums, k)
        is_close = (
            isinstance(actual, list)
            and len(actual) == len(expected)
            and all(abs(a - e) < 1e-6 for a, e in zip(actual, expected))
        )
        if is_close:
            print(f"[PASS] Test {i}: {desc}")
            passed += 1
        else:
            print(f"[FAIL] Test {i}: {desc} | Expected {expected}, got {actual}")

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
