class Solution:
    def fib(self, n: int) -> int:
        if n==0:
            return 0    #base case


        dp  = [0]*(n+1)    # table
        dp[1] = 1
        for i in range(2,n+1):   
            dp[i] = dp[i-1] + dp[i-2]  
        
        return dp[n]
        # this is tabular method, where we use bottom up approach
        