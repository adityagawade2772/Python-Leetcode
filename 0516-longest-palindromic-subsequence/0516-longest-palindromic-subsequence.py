class Solution:
    def longestPalindromeSubseq(self, s: str) -> int:
        n = len(s)
        rev = s[::-1]
        dp = [[-1 for _ in range(n+1)]for _ in range(n+1)]
        for i in range(n+1):
            dp[0][i]= 0
        for j in range(n+1):
            dp[j][0]= 0
        
        for ind1 in range(1,n+1):
            for ind2 in range(1,n+1):
                if s[ind1-1] == rev[ind2-1]:
                    dp[ind1][ind2] = 1+ dp[ind1-1][ind2-1]
                else:
                    dp[ind1][ind2] = max(dp[ind1-1][ind2],dp[ind1][ind2-1])

        return dp[n][n]

        