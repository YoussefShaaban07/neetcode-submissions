class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        max_profit=0
        buy=prices[0]
        for p in prices[1:]:
                buy= min(p, buy)
                max_profit=max(max_profit, p-buy)
        return max_profit

