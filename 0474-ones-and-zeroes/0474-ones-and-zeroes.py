class Solution:
    


    def findMaxForm(self, strs: list[str], m: int, n: int) -> int:

        def solve(i,a,b,strs,dp):
            if i < 0:
                return 0
            zero =0
            one =0
            if dp[i][a][b] != -1:
                return dp[i][a][b]
            for ch in strs[i]:
                if ch =='0':
                    zero += 1
                else:
                    one += 1
            pick =0
            if zero <= a and one <= b:
                pick = 1 + solve(i-1,a- zero, b-one,strs,dp)


            notpick = solve(i-1,a,b,strs,dp)

            dp[i][a][b]= max(pick,notpick)
            return dp[i][a][b]

        dp =  [[[-1 for _ in range(n+1)]for _ in range(m+1)]for _ in range(len(strs))]
        
        return solve(len(strs)-1,m,n,strs,dp)