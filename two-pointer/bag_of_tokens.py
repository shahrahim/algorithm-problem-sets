"""
Problem: Bag of Tokens

You start with an initial power, an initial score of 0, 
and a bag of tokens where tokens[i] is the value of the i-th token. 
Your goal is to maximize your total score by playing each token at most once in either of two ways:
• Face-up: If your current power >= tokens[i], lose tokens[i] power and gain 1 score.
• Face-down: If your current score >= 1, gain tokens[i] power and lose 1 score.
Return the maximum possible score you can achieve after playing any number of tokens (you do not have to play all tokens).

Examples

• Input: tokens = list((100,)), power = 50 → Output: 0 (Cannot play face-up or face-down)
• Input: tokens = list((200, 100)), power = 150 → Output: 1 (Play 100 face-up → power=50, score=1; stop before playing 200 face-down)
• Input: tokens = list((100, 200, 300, 400)), power = 200 → Output: 2 (Play 100 face-up → score=1, power=100; play 400 face-down → score=0, power=500; play 200 & 300 face-up → score=2)
                        1 -> 
Constraints

• 0 <= len(tokens) <= 1000
• 0 <= tokens[i], power < 10^4
• Target Complexity: O(n log n) time (due to sorting), O(1) extra space

"""

def bag_of_tokens_score(tokens: list[int], power: int) -> int:
    left, right = 0, len(tokens) - 1
    score = 0

    while left <= right:

        if tokens[right] <= power:
            power -= tokens[right]
            score += 1
            right -= 1
        elif tokens[left] <= power:
            power -= tokens[left]
            score += 1
            left += 1
        elif score > 0:
            power += tokens[right]
            right -= 1

        
            
            



def run_tests():
    test_cases = [
        (list((100,)), 50, 0),
        (list((200, 100)), 150, 1),
        (list((100, 200, 300, 400)), 200, 2),
        (list(), 100, 0),
        (list((50, 50, 50)), 50, 1),
        (list((25, 91)), 99, 1),
        (list((71, 55, 82)), 54, 0),
        (list((10, 20, 30, 40, 50)), 10, 2),
    ]

    for i, (tokens, power, expected) in enumerate(test_cases, 1):
        arr = tokens.copy()
        result = bag_of_tokens_score(arr, power)
        assert result == expected, f"Test {i} failed: tokens={tokens}, power={power}, expected={expected}, got={result}"
    print(f"All {len(test_cases)} tests passed!")

if __name__ == "__main__":
    run_tests()
