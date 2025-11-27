def lcs(X: str, Y: str) -> str:
    n, m = len(X), len(Y)
    dp = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for j in range(1, m+1):
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    # reconstruct LCS
    i, j = n, m
    res = []
    while i > 0 and j > 0:
        if X[i-1] == Y[j-1]:
            res.append(X[i-1])
            i -= 1
            j -= 1
        elif dp[i-1][j] >= dp[i][j-1]:
            i -= 1
        else:
            j -= 1
    return ''.join(reversed(res))

def lcs_length(X: str, Y: str) -> int:
    # Optional helper if you want the length only
    n, m = len(X), len(Y)
    dp = [[0]*(m+1) for _ in range(n+1)]
    for i in range(1, n+1):
        for j in range(1, m+1):
            if X[i-1] == Y[j-1]:
                dp[i][j] = dp[i-1][j-1] + 1
            else:
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[n][m]

# Example
if __name__ == "__main__":
    X = "AGGTAB"
    Y = "GXTXAYB"
    print("LCS:", lcs(X, Y))            #
    print("Length:", lcs_length(X, Y))  