class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        r = 1
        buy = 0
        sell = 0
        while r < len(prices) - 1:
            if prices[r] > prices[l]:
                sell = max(sell,prices[r])
                if buy == 0:
                    buy = prices[l]
                else:
                    buy = min(buy,prices[l])
            r += 1
            l += 1
        return sell - buy


        