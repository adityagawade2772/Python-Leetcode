class Solution:
    def solve(self, ind1,ind2,text1,text2):
        if ind1 < 0 or ind2<0:
            return 0
        if text1[ind1] == text2[ind2]:
            return 1+self.solve(ind1-1,ind2-1,text1,text2)
        return max(self.solve(ind1-1,ind2,text1,text2),self.solve(ind1,ind2-1,text1,text2))
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        m = len(text1)
        n = len(text2)
        dp = [[-1 for _ in range(n+1)]for _ in range(m+1)]
        for ind2 in range(n+1):
            dp [0][ind2] =0

        for ind1 in range(m+1):
            dp[ind1][0] =0
        
        for ind1 in range(1,m+1):
            for ind2 in range(1,n+1):
                if text1[ind1-1] == text2[ind2-1]:
                    dp[ind1][ind2] = 1 + dp[ind1-1][ind2-1]

                else:
                    dp[ind1][ind2] = max(dp[ind1-1][ind2],dp[ind1][ind2-1])
        
        return dp[m][n]