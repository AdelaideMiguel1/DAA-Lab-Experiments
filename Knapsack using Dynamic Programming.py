from typing import List

def knapsack(weights: List[int], values: List[int], W: int) -> int:
    """
    0/1 Knapsack: maximize value with total weight <= W.
    weights[i], values[i] correspond to item i (0-based).
    """
    n = len(weights)
    dp = [[0] * (W + 1) for _ in range(n + 1)]

    for i in range(1, n + 1):
        wt = weights[i - 1]
        val = values[i - 1]
        for w in range(W + 1):
            if wt <= w:
                dp[i][w] = max(dp[i - 1][w], val + dp[i - 1][w - wt])
            else:
                dp[i][w] = dp[i - 1][w]
    return dp[n][W]

# Example usage
if __name__ == "__main__":
    weights = [2, 3, 4, 5]
    values  = [3, 4, 5, 6]
    capacity = 5
    print("Maximum value:", knapsack(weights, values, capacity))
