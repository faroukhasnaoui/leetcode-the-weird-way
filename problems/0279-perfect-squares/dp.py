"""The usual answer: dynamic programming over every number up to n.
O(n·sqrt(n)) time, O(n) space."""


class Solution:
    def numSquares(self, n: int) -> int:
        dp = [0] + [n] * n                 # dp[i] = fewest squares adding up to i
        for i in range(1, n + 1):
            j = 1
            while j * j <= i:
                dp[i] = min(dp[i], dp[i - j * j] + 1)
                j += 1
        return dp[n]
