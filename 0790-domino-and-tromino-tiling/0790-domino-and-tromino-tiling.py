
class Solution:
    def solve(self, i, dp):
        if i == 0:
            return 1
        if i == 1:
            return 1
        if i == 2:
            return 2
        if i == 3:
            return 5

        if dp[i] != -1:
            return dp[i]

        dp[i] = (2 * self.solve(i-1, dp) + self.solve(i-3, dp)) % (10**9 + 7)

        return dp[i]

    def numTilings(self, n: int) -> int:
        dp = [-1] * (n + 1)
        return self.solve(n, dp)
