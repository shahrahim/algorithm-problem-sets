"""

Problem Summary

Given an array of positive integers nums and a positive integer target, return the minimal length of a contiguous subarray of which the sum is greater than or equal to target. If there is no such subarray, return 0.

Examples

• Example 1:
	• Input: target = 7, nums = [2, 3, 1, 2, 4, 3]
	• Output: 2
• Example 2:
	• Input: target = 4, nums = [1, 4, 4]
	• Output: 1
• Example 3:
	• Input: target = 11, nums = [1, 1, 1, 1, 1, 1, 1, 1]
	• Output: 0
• Example 4:
	• Input: target = 15, nums = [1, 2, 3, 4, 5]
	• Output: 5
• Example 5:
	• Input: target = 6, nums = [10, 2, 3]
	• Output: 1

"""

def minSubArrayLen(target, nums) -> int:
    running_sum = 0
    min_len = float('inf')
    left = 0

    for right in range(len(nums)):
        running_sum += nums[right]

        while running_sum >= target:
            min_len = min(min_len, right - left + 1)        
            running_sum -= nums[left]
            left += 1

    return 0 if min_len == float('inf') else min_len 


def run_tests():
    def brute_force(target: int, nums: list[int]) -> int:
        n = len(nums)
        min_len = float("inf")
        for i in range(n):
            curr_sum = 0
            for j in range(i, n):
                curr_sum += nums[j]
                if curr_sum >= target:
                    min_len = min(min_len, j - i + 1)
                    break
        return 0 if min_len == float("inf") else min_len

    test_cases = [
        # (target, nums, description)
        (7, [2, 3, 1, 2, 4, 3], "Example 1: Standard case"),
        (4, [1, 4, 4], "Example 2: Single element meets target"),
        (11, [1, 1, 1, 1, 1, 1, 1, 1], "Example 3: No valid subarray"),
        (15, [1, 2, 3, 4, 5], "Example 4: Entire array needed"),
        (6, [10, 2, 3], "Example 5: First element exceeds target"),
        (5, [5], "Single element array (valid)"),
        (6, [5], "Single element array (invalid)"),
        (10, [1, 2, 3, 4, 10], "Optimal answer at the very end"),
    ]

    for target, nums, desc in test_cases:
        expected = brute_force(target, nums)
        actual = minSubArrayLen(target, nums)  # Update if inside a Solution class
        assert actual == expected, (
            f"FAILED [{desc}]\n"
            f"  Input: target={target}, nums={nums}\n"
            f"  Expected: {expected}\n"
            f"  Got:      {actual}"
        )
        print(f"PASS: {desc} -> {actual}")

    print("\nAll test cases passed!")


if __name__ == "__main__":
    run_tests()
