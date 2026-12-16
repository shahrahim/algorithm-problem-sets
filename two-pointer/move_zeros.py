"""
Problem: Move Zeroes

Given an integer array nums, move all 0s to the end of it while maintaining the relative order of the non-zero elements.
• You must modify nums in-place without making a copy of the array.
• Do not return anything (modify nums directly).

Examples

• Input: nums = [0, 1, 0, 3, 12] → Result: [1, 3, 12, 0, 0]
• Input: nums = [0] → Result: [0]
• Input: nums = [1, 2, 3] → Result: [1, 2, 3]

Constraints

• 1 <= len(nums) <= 10^4
• -2^31 <= nums[i] <= 2^31 - 1
• Target Complexity: O(n) time, O(1) extra space

"""

def move_zeroes(nums: list[int]) -> None:
    slow = 0

    for fast in range(len(nums)):
        if nums[fast] != 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1


def run_tests():
    test_cases = [
        ([0, 1, 0, 3, 12], [1, 3, 12, 0, 0]),
        ([0], [0]),
        ([1, 2, 3], [1, 2, 3]),
        ([0, 0, 1], [1, 0, 0]),
        ([4, 2, 4, 0, 0, 3, 0, 5, 1, 0], [4, 2, 4, 3, 5, 1, 0, 0, 0, 0]),
        ([-1, 0, -5, 0, 2], [-1, -5, 2, 0, 0]),
    ]

    for i, (nums, expected) in enumerate(test_cases, 1):
        arr = nums.copy()
        move_zeroes(arr)
        assert arr == expected, f"Test {i} failed: input={nums}, expected={expected}, got={arr}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
