class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        l = 0
        res = 0
        for r in range(l + 1, len(prices)):
            if prices[l] < prices[r]:
                if prices[r] - prices[l] > res:
                    res = prices[r] - prices[l]
                while r < len(prices):
                    if prices[r] - prices[l] > res:
                        res = prices[r] - prices[l]
                    r += 1
            l += 1
        return res






        