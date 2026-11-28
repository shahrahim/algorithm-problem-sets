from collections import deque
"""
Last Negative Number in Every Window of Size k

Problem Statement:
Given an array of integers arr and an integer k, return an array containing the last (rightmost) 
negative integer in every contiguous subarray (window) of size k. 
If a window contains no negative integers, append 0.

Example:
• Input: arr = [-10, 20, -30, -40, 50, 60, -70, 80, 90], k = 3
• Output: [-30, -40, -40, -40, -70, -70, -70]
	• Window [-10, 20, -30] -> last negative is -30
	• Window [20, -30, -40] -> last negative is -40
	• Window [-30, -40, 50] -> last negative is -40

"""

"""
PASS: Standard mixed case -> [-30, -40, -40, -40, -70, -70, -70]
PASS: No negatives at all -> [0, 0, 0]
PASS: All negatives -> [-2, -3, -4]
PASS: Window size k = 1 -> [0, -5, 0, 0, -1]
PASS: Window size k = len(arr) -> [-9]
PASS: Negative only at the very start -> [-8, 0, 0]
PASS: Negative only at the very end -> [0, 0, -8]
"""

def lastNegativeInteger(arr, k) -> list[int]:

    q = deque()
    negatives = []
    left = 0

    for right in range(len(arr)):
        
        if arr[right] < 0:
            q.append(right)

        if right - left + 1 == k:
            if q:
                negatives.append(arr[q[-1]])
            else:
                negatives.append(0)

            if q and q[-1] == left:
                q = deque()

            left += 1

    return negatives


def run_tests():
    # Brute-force reference to verify correctness on any input
    def brute_force(arr: list[int], k: int) -> list[int]:
        if not arr or k <= 0 or k > len(arr):
            return []
        res = []
        for i in range(len(arr) - k + 1):
            window = arr[i : i + k]
            negs = [x for x in window if x < 0]
            res.append(negs[-1] if negs else 0)
        return res

    test_cases = [
        # (arr, k, description)
        ([-10, 20, -30, -40, 50, 60, -70, 80, 90], 3, "Standard mixed case"),
        ([1, 2, 3, 4, 5], 3, "No negatives at all"),
        ([-1, -2, -3, -4], 2, "All negatives"),
        ([10, -5, 20, 30, -1], 1, "Window size k = 1"),
        ([4, -2, 7, -9, 1], 5, "Window size k = len(arr)"),
        ([-8, 1, 2, 3, 4], 3, "Negative only at the very start"),
        ([1, 2, 3, 4, -8], 3, "Negative only at the very end"),
    ]

    for arr, k, desc in test_cases:
        expected = brute_force(arr, k)
        actual = lastNegativeInteger(arr, k)  # Rename if your method name differs
        assert actual == expected, (
            f"FAILED [{desc}]\n"
            f"  Input: arr={arr}, k={k}\n"
            f"  Expected: {expected}\n"
            f"  Got:      {actual}"
        )
        print(f"PASS: {desc} -> {actual}")

    print("\nAll test cases passed!")


if __name__ == "__main__":
    run_tests()
