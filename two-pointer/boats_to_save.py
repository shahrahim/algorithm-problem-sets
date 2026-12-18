"""
Problem: Boats to Save People

You are given an array people where people[i] is the weight of the i-th person, 
and an infinite number of boats where each boat can carry a maximum weight of limit. 
Each boat carries at most two people at the same time, provided the sum of their weights is at most limit.
Return the minimum number of boats to carry every given person.

Examples

• Input: people = list((1, 2)), limit = 3 → Output: 1 (1 boat carries (1, 2))
• Input: people = list((3, 2, 2, 1)), limit = 3 → Output: 3 (boats: (1, 2), (2), (3))
• Input: people = list((3, 5, 3, 4)), limit = 5 → Output: 4 (boats: (3), (3), (4), (5))

Constraints

• 1 <= len(people) <= 5 * 10^4
• 1 <= people[i] <= limit <= 3 * 10^4
• Target Complexity: O(n log n) time (due to sorting), O(1) extra space

"""

def num_rescue_boats(people: list[int], limit: int) -> int:
    people.sort()
    left, right = 0, len(people) - 1
    boats = 0

    while left <= right:
        if people[left] + people[right] <= limit:
            left += 1
        
        boats += 1
        right -= 1

    return boats




def run_tests():
    test_cases = [
        (list((1, 2)), 3, 1),
        (list((3, 2, 2, 1)), 3, 3),
        (list((3, 5, 3, 4)), 5, 4),
        (list((5,)), 5, 1),
        (list((2, 2, 2, 2)), 4, 2),
        (list((1, 1, 1, 1)), 3, 2),
        (list((3, 1, 7)), 7, 2),
        (list((5, 1, 4, 2)), 6, 2),
    ]

    for i, (people, limit, expected) in enumerate(test_cases, 1):
        arr = people.copy()
        result = num_rescue_boats(arr, limit)
        assert result == expected, f"Test {i} failed: people={people}, limit={limit}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
