class Solution:
    def rec(self,i, curr_sum,stones,total,dp):
        # base case
        if i==len(stones):
            return abs(curr_sum-(total-curr_sum))
        
        if dp[i][curr_sum]!=-1:
            return dp[i][curr_sum]

        # take
        take=self.rec(i+1,curr_sum+stones[i],stones,total,dp)
        # not take
        not_take=self.rec(i+1,curr_sum,stones,total,dp)

        dp[i][curr_sum]=min(take,not_take)
        return dp[i][curr_sum]

    def lastStoneWeightII(self, stones: list[int]) -> int:
        n=len(stones)
        total=sum(stones)
        dp=[[-1 for j in range(total+1)] for j in range(n+1)]
        return self.rec(0,0,stones,total,dp)