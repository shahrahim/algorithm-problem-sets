"""

First Duplicate (Repeated) Value in Every Window of Size k

Suggested filename: first_dup_window.py

Problem Statement

Given an array of integers arr and an integer k, return an array containing the 
first element (earliest by index in the window) that appears at least twice within each contiguous window of size k. 
If a window has no duplicate elements, append -1.

Example

• Input: arr = [4, 2, 4, 5, 2, 7, 7, 1], k = 4
• Output: [4, 2, 2, 7, 7]
	• Window 1: [4, 2, 4, 5] -> 4 appears twice -> earliest duplicate is 4
	• Window 2: [2, 4, 5, 2] -> 2 appears twice -> earliest duplicate is 2
	• Window 3: [4, 5, 2, 7] -> all unique -> -1 (Wait: let's check index 2..5: [4, 5, 2, 7] has no duplicates! 
        So Window 3 is -1, Window 4 [5, 2, 7, 7] is 7, Window 5 [2, 7, 7, 1] is 7 -> Output: [4, 2, -1, 7, 7])

"""

from collections import deque, defaultdict

def firstDuplicateInWindow(arr: list[int], k: int) -> list[int]:
    freq = defaultdict(int)
    q = deque()  # Stores all indices in current window in order of appearance
    dupes = []
    left = 0

    for right in range(len(arr)):
        # 1. Expand
        freq[arr[right]] += 1
        q.append[right]

        # 2. Window hits size k
        if right - left + 1 == k:
            # Clean front of queue: evict out-of-window indices OR non-duplicates
            while q and (q[0] < left or freq[arr[q[0]]] < 2):
                q.popleft()

            """
            l
            2 1 2 4 4 7 9 0 2
                    r

            q = 0 <- 1 <- 2 <- 3 <- 4

            freq = {2: 2, 1: 1, 4: 2} 

            """

            dupes.append(arr[q] if q else -1)

            # 3. Shrink
            freq[arr[left]] -= 1
            left += 1

    return dupes


def run_tests():
    def brute_force(arr: list[int], k: int) -> list[int]:
        if not arr or k <= 0 or k > len(arr):
            return []
        res = []
        for i in range(len(arr) - k + 1):
            window = arr[i : i + k]
            found = -1
            for val in window:
                if window.count(val) >= 2:
                    found = val
                    break
            res.append(found)
        return res

    test_cases = [
        ([4, 2, 4, 5, 2, 7, 7, 1], 4, "Standard mixed case"),
        ([1, 2, 3, 4, 5], 3, "No duplicates at all"),
        ([5, 5, 5, 5], 2, "All identical elements"),
        ([1, 2, 1, 3, 2, 3], 3, "Overlapping duplicates shifting"),
        ([9, 8, 7, 8, 9], 5, "Window size k = len(arr)"),
    ]

    for arr, k, desc in test_cases:
        expected = brute_force(arr, k)
        actual = firstDuplicateInWindow(arr, k)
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
