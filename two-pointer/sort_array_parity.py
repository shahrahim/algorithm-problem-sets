"""
Problem: Sort Array By Parity

Given an integer array nums, move all the even integers to the beginning of the array followed by all the odd integers.
• Modify nums in-place (or return the modified array—any order among the evens and odds is valid).

Examples

• Input: nums = [3, 1, 2, 4] → Output: [2, 4, 3, 1] (Any ordering where all evens precede all odds, such as [4, 2, 3, 1], is accepted)
• Input: nums = [0] → Output: [0]
• Input: nums = [1, 3, 5] → Output: [1, 3, 5]

Constraints

• 1 <= len(nums) <= 5000
• 0 <= nums[i] <= 5000
• Target Complexity: O(n) time, O(1) extra space

"""

def sort_array_by_parity(nums: list[int]) -> list[int]:
    slow = 0

    for fast in range(len(nums)):

        if nums[fast] % 2 == 0:
            nums[slow], nums[fast] = nums[fast], nums[slow]
            slow += 1

    return nums

def run_tests():
    test_cases = [
        list((3, 1, 2, 4)),
        list((0,)),
        list((1, 3, 5)),
        list((2, 4, 6)),
        list((1, 2, 3, 4, 5, 6)),
        list((0, 1, 2)),
    ]

    for i, nums in enumerate(test_cases, 1):
        arr = nums.copy()
        res = sort_array_by_parity(arr)
        # Support both in-place mutation and returning the list
        output = res if res is not None else arr

        assert sorted(output) == sorted(nums), f"Test {i} failed: elements altered {output}"
        # Verify no odd number appears before an even number
        seen_odd = False
        for x in output:
            if x % 2 != 0:
                seen_odd = True
            else:
                assert not seen_odd, f"Test {i} failed: even {x} found after odd in {output}"

    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
