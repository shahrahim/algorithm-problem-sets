"""
Problem: Apply Operations to an Array

Given a 0-indexed integer array nums of size n, apply n - 1 sequential operations from i = 0 to n - 2:
• If nums[i] == nums[i + 1], multiply nums[i] by 2 and set nums[i + 1] = 0.
• Otherwise, skip this operation.
After completing all n - 1 operations, 
shift all 0s to the end of the array while maintaining the relative order of the non-zero elements, 
and return the resulting array.

Examples

• Input: nums = list((1, 2, 2, 1, 1, 0)) → Output: list((1, 4, 2, 0, 0, 0))
• Input: nums = list((0, 1)) → Output: list((1, 0))
• Input: nums = list((2, 2, 2, 2)) → Output: list((4, 4, 0, 0))

Constraints

• 2 <= len(nums) <= 2000
• 0 <= nums[i] <= 1000
"""

def apply_operations(nums: list[int]) -> list[int]:
    if len(nums) <= 1:
        return nums


    for i in range(len(nums) - 1):
        if nums[i] == nums[i + 1]:
            nums[i], nums[i + 1] = nums[i] * 2, 0

    slow = 0
    for fast in range(len(nums)):

        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

    return nums


def run_tests():
    test_cases = [
        (list((1, 2, 2, 1, 1, 0)), list((1, 4, 2, 0, 0, 0))),
        (list((0, 1)), list((1, 0))),
        (list((2, 2, 2, 2)), list((4, 4, 0, 0))),
        (list((0, 0, 0)), list((0, 0, 0))),
        (list((1, 2, 3, 4)), list((1, 2, 3, 4))),
        (list((847, 847, 0, 0, 0, 399, 416, 416, 879, 879, 206, 206, 206, 272)),
         list((1694, 399, 832, 1758, 412, 206, 272, 0, 0, 0, 0, 0, 0, 0))),
    ]

    for i, (nums, expected) in enumerate(test_cases, 1):
        arr = nums.copy()
        result = apply_operations(arr)
        assert result == expected, f"Test {i} failed: input={nums}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
