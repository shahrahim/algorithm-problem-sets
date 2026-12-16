"""
Problem: Remove Element

Given an integer array nums and an integer val, remove all occurrences of val in nums in-place. 
The relative order of the remaining elements may be changed.
Return k, the number of elements in nums that are not equal to val. 
The first k elements of nums must hold those remaining elements (anything beyond index k - 1 does not matter).

Examples

• Input: nums = [3, 2, 2, 3], val = 3 → Output: k = 2, nums[:2] = [2, 2]
• Input: nums = [0, 1, 2, 2, 3, 0, 4, 2], val = 2 → Output: k = 5, nums[:5] contains [0, 1, 3, 0, 4] (in any order)
• Input: nums = [], val = 1 → Output: k = 0, nums[:0] = []

Constraints

• 0 <= len(nums) <= 100
• 0 <= nums[i] <= 50
• 0 <= val <= 100
• Target Complexity: O(n) time, O(1) extra space

"""

def remove_element(nums: list[int], val: int) -> int:
    slow = 0

    for fast in range(len(nums)):

        if nums[fast] != val:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

    return slow


def run_tests():
    test_cases = [
        ([3, 2, 2, 3], 3, [2, 2]),
        ([0, 1, 2, 2, 3, 0, 4, 2], 2, [0, 1, 3, 0, 4]),
        ([], 1, []),
        ([2, 2, 2], 2, []),
        ([1, 2, 3], 4, [1, 2, 3]),
        ([4, 5], 4, [5]),
    ]

    for i, (nums, val, expected_elements) in enumerate(test_cases, 1):
        arr = nums.copy()
        k = remove_element(arr, val)
        assert k == len(expected_elements), f"Test {i} failed: expected k={len(expected_elements)}, got {k}"
        assert sorted(arr[:k]) == sorted(expected_elements), f"Test {i} failed: expected elements {expected_elements}, got {arr[:k]}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
