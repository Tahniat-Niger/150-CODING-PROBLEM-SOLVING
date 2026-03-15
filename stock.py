def maxProfit(prices):
    n = len(prices)
    profit = 0
    i = 1
    k = 0
    buy = prices[0]
    profit = 0

    while i < n:
        if prices[i] > buy:
            k = prices[i] - buy
        else:
            buy = prices[i]
        
        if k > profit :
            profit = k
        #print(i, buy, k, profit)
        i += 1
    return profit

    
if __name__ == "__main__":
    prices = [0,0,0,1]
    profit = maxProfit(prices)

    print(profit)