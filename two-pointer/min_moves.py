"""
There are n seats and n students in a room. 
You are given two integer arrays of length n: seats (positions of the seats) and students (positions of the students).
In one move, you can increase or decrease the position of any student by 1 (moving from x to x + 1 or x - 1). 
Return the minimum number of moves required to move each student 
to a seat such that no two students are in the same seat.
(Note: Multiple seats or students may start at the same initial position).

Examples

• Input: seats = list((3, 1, 5)), students = list((2, 7, 4)) → Output: 4 (Match 1->2 (1 move), 3->4 (1 move), 5->7 (2 moves))
• Input: seats = list((4, 1, 5, 9)), students = list((1, 3, 2, 6)) → Output: 7
• Input: seats = list((2, 2, 6, 6)), students = list((1, 3, 2, 6)) → Output: 4

Constraints

• n == len(seats) == len(students)
• 1 <= n <= 100
• 1 <= seats[i], students[j] <= 100
• Target Complexity: O(n log n) time (due to sorting), O(1) extra space

"""

def min_moves_to_seat(seats: list[int], students: list[int]) -> int:
    seats.sort()
    students.sort()
    total_moves = 0

    for i in range(len(seats)):
        total_moves += abs(seats[i] - students[i])

    return total_moves


def run_tests():
    test_cases = [
        (list((3, 1, 5)), list((2, 7, 4)), 4),
        (list((4, 1, 5, 9)), list((1, 3, 2, 6)), 7),
        (list((2, 2, 6, 6)), list((1, 3, 2, 6)), 4),
        (list((5,)), list((5,)), 0),
        (list((1, 10)), list((10, 1)), 0),
        (list((1, 2, 3)), list((4, 5, 6)), 9),
    ]

    for i, (seats, students, expected) in enumerate(test_cases, 1):
        s_copy, st_copy = seats.copy(), students.copy()
        result = min_moves_to_seat(s_copy, st_copy)
        assert result == expected, f"Test {i} failed: seats={seats}, students={students}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
