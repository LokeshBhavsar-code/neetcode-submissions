class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        worst,best=float('inf'),0

        for i in prices:
            worst=min(worst,i)
            best=max(best,i-worst)

        return best