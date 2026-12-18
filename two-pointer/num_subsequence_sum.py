"""

Problem: Number of Subsequences That Satisfy the Given Sum Condition

You are given an array of integers nums and an integer target.
Return the number of non-empty subsequences of nums such that the 
sum of the minimum and maximum element on it is less than or equal to target. 
Since the answer may be too large, return it modulo 10^9 + 7.
(Note: Because only the minimum and maximum values of a subsequence matter, 
sorting nums does not change the count of valid subsequences).

Examples

• Input: nums = list((3, 5, 6, 7)), target = 9 → Output: 4 (valid subsequences: [3], [3, 5], [3, 5, 6], [3, 6])
• Input: nums = list((3, 3, 6, 8)), target = 10 → Output: 6
• Input: nums = list((2, 3, 3, 4, 6, 7)), target = 12 → Output: 61

Constraints

• 1 <= len(nums) <= 10^5
• 1 <= nums[i], target <= 10^6
• Target Complexity: O(n log n) time, O(1) extra space (or O(n) if precomputing powers of 2)

"""

def num_subseq(nums: list[int], target: int) -> int:
    MOD = 10**9 + 7
    nums.sort()
    
    left, right = 0, len(nums) - 1
    valid_subsequences = 0

    while left <= right:
        if nums[left] + nums[right] <= target:
            # Lock nums[left] as the minimum; every element between left+1 and right
            # can be independently included or excluded (2^(right - left) subsets).
            choices = right - left
            valid_subsequences = (valid_subsequences + pow(2, choices, MOD)) % MOD
            left += 1
        else:
            right -= 1

    return valid_subsequences


def run_tests():
    test_cases = [
        (list((3, 5, 6, 7)), 9, 4),
        (list((3, 3, 6, 8)), 10, 6),
        (list((2, 3, 3, 4, 6, 7)), 12, 61),
        (list((5, 2, 4, 1, 7, 6, 8)), 16, 127),
        (list((10, 20)), 5, 0),
        (list((4,)), 8, 1),
        (list((4,)), 7, 0),
    ]

    for i, (nums, target, expected) in enumerate(test_cases, 1):
        arr = nums.copy()
        result = num_subseq(arr, target)
        assert result == expected, f"Test {i} failed: nums={nums}, target={target}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
