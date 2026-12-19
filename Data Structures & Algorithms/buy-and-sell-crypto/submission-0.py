class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        l,r = 0,1
        maxProfit = 0
        
        while r < n:
            if prices[r] < prices[l]:
                l = r
            else:
                profit = prices[r] - prices[l]
                if profit > maxProfit:
                    maxProfit = profit
            r += 1
        return maxProfit
            

            

            



