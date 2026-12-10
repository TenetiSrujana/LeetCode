class Solution(object):
    def maxProfit(self, prices):
        min_price = prices[0]
        max_price = 0

        for price in prices :
            min_price = min(min_price, price)            
            profit = price - min_price
            max_price = max(max_price, profit)

        return max_price