"""
Problem: Container With Most Water

You are given an integer array height of length n. 
There are n vertical lines drawn such that the two endpoints of the i-th line are (i, 0) and (i, height[i]).
Find two lines that together with the x-axis form a container that holds the most water. 
Return the maximum amount of water a container can store.
• You may not slant the container.
• Formula: area = min(height[left], height[right]) * (right - left)

Examples

• Input: height = list((1, 8, 6, 2, 5, 4, 8, 3, 7)) → Output: 49 (lines at index 1 and 8: min(8, 7) * (8 - 1) = 49)
• Input: height = list((1, 1)) → Output: 1

Constraints

• 2 <= len(height) <= 10^5
• 0 <= height[i] <= 10^4
• Target Complexity: O(n) time, O(1) extra space

"""

def max_area(height: list[int]) -> int:
    left, right = 0, len(height) - 1
    volume = 0

    while left < right:
        width = right - left
        min_height = min(height[left], height[right])
        volume = max(volume, width * min_height)

        if height[left] < height[right]:
            left += 1
        else:
            right -= 1

    return volume


def run_tests():
    test_cases = [
        (list((1, 8, 6, 2, 5, 4, 8, 3, 7)), 49),
        (list((1, 1)), 1),
        (list((4, 3, 2, 1, 4)), 16),
        (list((1, 2, 1)), 2),
        (list((2, 3, 4, 5, 18, 17, 6)), 17),
        (list((0, 0)), 0),
    ]

    for i, (height, expected) in enumerate(test_cases, 1):
        result = max_area(height)
        assert result == expected, f"Test {i} failed: height={height}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
