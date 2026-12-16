"""

Problem: Contains Duplicate II

Given an integer array nums and an integer k, return True 
if there are two distinct indices i and j in the array such that:
1. nums[i] == nums[j]
2. abs(i - j) <= k
Otherwise, return False.

Examples

• Example 1:
	• Input: nums = [ 1, 2, 3, 1 ], k = 3
	• Output: True
• Example 2:
	• Input: nums = [ 1, 0, 1, 1 ], k = 1
	• Output: True
• Example 3:
	• Input: nums = [ 1, 2, 3, 1, 2, 3 ], k = 2
	• Output: False


Constraints

• 1 <= len(nums) <= 10^5
• -10^9 <= nums[i] <= 10^9
• 0 <= k <= 10^5

"""

from typing import List


def contains_nearby_duplicate(nums: List[int], k: int) -> bool:
    # Write your solution here
    last_seen = set()
    left, right = 0, len(nums) - 1

    while left < right:
        pass


def run_tests() -> None:
    test_cases = [
        # (nums, k, expected, description)
        ([1, 2, 3, 1], 3, True, "Basic match at exact distance k"),
        ([1, 0, 1, 1], 1, True, "Multiple duplicates, closest within k"),
        ([1, 2, 3, 1, 2, 3], 2, False, "Duplicates exist, but all > k apart"),
        ([1, 2, 3, 4, 5], 3, False, "All unique elements"),
        ([1], 1, False, "Single element array"),
        ([1, 1], 0, False, "k = 0 requires distinct indices, so always False"),
        ([99, 99], 2, True, "k larger than array length"),
        ([1, 2, 3, 4, 1], 3, False, "Distance is 4, just outside k = 3"),
        ([-1, -2, -3, -1], 3, True, "Negative numbers"),
    ]

    passed = 0
    for i, (nums, k, expected, desc) in enumerate(test_cases, 1):
        result = contains_nearby_duplicate(nums.copy(), k)
        if result == expected:
            passed += 1
            print(f"✅ Test {i} passed: {desc}")
        else:
            print(
                f"❌ Test {i} failed ({desc}): "
                f"nums={nums}, k={k} -> got {result}, expected {expected}"
            )

    print(f"\nPassed {passed}/{len(test_cases)} tests.")


if __name__ == "__main__":
    run_tests()
