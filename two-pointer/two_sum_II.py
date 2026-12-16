"""
Problem: Two Sum II - Input Array Is Sorted

Given a 1-indexed array of integers numbers sorted in non-decreasing order, find two numbers that add up to target. Return their 1-based indices as [index1, index2] where 1 <= index1 < index2 <= len(numbers).
• There is exactly one valid solution.
• You may not use the same element twice.

Examples

• Input: numbers = [2, 7, 11, 15], target = 9 → Output: [1, 2]
• Input: numbers = [2, 3, 4], target = 6 → Output: [1, 3]
• Input: numbers = [-1, 0], target = -1 → Output: [1, 2]

Constraints

• 2 <= len(numbers) <= 3 * 10^4
• -1000 <= numbers[i] <= 1000
• Target Complexity: O(n) time, O(1) extra space

"""

def two_sum(numbers: list[int], target: int) -> list[int]:
    left, right = 0, len(numbers) - 1

    while left < right:
        total = numbers[left] + numbers[right]

        if total == target:
            return [left + 1, right + 1]
        
        if total < target:
            left += 1
        else:
            right -= 1

    return [-1, -1]
        

def run_tests():
    test_cases = [
        ([2, 7, 11, 15], 9, [1, 2]),
        ([2, 3, 4], 6, [1, 3]),
        ([-1, 0], -1, [1, 2]),
        ([-5, -2, 0, 3, 8], 1, [2, 4]),
        ([1, 2, 3, 4, 4, 9], 8, [4, 5]),
        ([5, 25, 75], 100, [2, 3]),
    ]

    for i, (numbers, target, expected) in enumerate(test_cases, 1):
        result = two_sum(numbers, target)
        assert result == expected, f"Test {i} failed: numbers={numbers}, target={target}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
