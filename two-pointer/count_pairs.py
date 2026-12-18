"""
Problem: Count Pairs Whose Sum is Less than Target

Given a 0-indexed integer array nums of length n and an integer target, 
return the number of pairs (i, j) such that 0 <= i < j < n and nums[i] + nums[j] < target.

Examples

• Input: nums = list((-1, 1, 2, 3, 1)), target = 2 → Output: 3 (valid pairs: (0, 1), (0, 2), (0, 4))
• Input: nums = list((-6, 2, 5, -2, -7, -1, 3)), target = -2 → Output: 10

Constraints

• 1 <= len(nums) <= 50
• -50 <= nums[i], target <= 50
• Target Complexity: O(n log n) time (due to sorting), O(1) extra space

"""

def count_pairs(nums: list[int], target: int) -> int:
    nums.sort()

    left, right = 0, len(nums) - 1
    pairs = 0

    while left < right:

        if nums[left] + nums[right] < target:
            pairs += right - left
            left += 1
        else:
            right -= 1

    return pairs

def run_tests():
    test_cases = [
        (list((-1, 1, 2, 3, 1)), 2, 3),
        (list((-6, 2, 5, -2, -7, -1, 3)), -2, 10),
        (list((1, 2, 3, 4)), 10, 6),
        (list((5, 6, 7)), 5, 0),
        (list((1,)), 5, 0),
        (list((-5, -5, -5)), -8, 3),
    ]

    for i, (nums, target, expected) in enumerate(test_cases, 1):
        arr = nums.copy()
        result = count_pairs(arr, target)
        assert result == expected, f"Test {i} failed: nums={nums}, target={target}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
