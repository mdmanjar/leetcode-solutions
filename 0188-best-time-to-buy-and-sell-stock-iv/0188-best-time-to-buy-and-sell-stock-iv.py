class Solution:
    def maxProfit(self, k: int, prices: List[int]) -> int:

        @lru_cache(None)

        def dfs(i,state,max_transactions):
            if i==len(prices) or max_transactions==0:return 0

            if state==0:
                return max(dfs(i+1,1,max_transactions)-prices[i],dfs(i+1,0,max_transactions))
            else:
                return max(dfs(i+1,0,max_transactions-1)+prices[i],dfs(i+1,1,max_transactions))
        return dfs(0,0,k)
        