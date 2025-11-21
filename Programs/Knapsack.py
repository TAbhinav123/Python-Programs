def knapsack(weights, values, capacity):
    n = len(values)

    # DP table: (n+1) x (capacity+1)
    dp = [[0 for _ in range(capacity + 1)] for _ in range(n + 1)]

    for i in range(1, n + 1):
        for w in range(1, capacity + 1):

            # If item can be included
            if weights[i - 1] <= w:
                dp[i][w] = max(
                    values[i - 1] + dp[i - 1][w -
                                              weights[i - 1]],  # include item
                    dp[i - 1][w]                                    # skip item
                )
            else:
                dp[i][w] = dp[i - 1][w]   # cannot include item

    return dp[n][capacity]


# Example usage
weights = [2, 3, 4, 5]
values = [3, 4, 5, 6]
capacity = 5

max_value = knapsack(weights, values, capacity)
print("Maximum value we can take =", max_value)
