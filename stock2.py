def maxProfit(prices):
    b = 0
    buy = 0
    s = 0
    sell = 0
    profit = 0
    n = len(prices)
    for i in range(n-1):
        if prices[i] < prices[i+1]:
            if b == 0:
                buy = prices[i]
                b = 1
                #print("Buy",buy)
        elif prices[i] > buy and b==1 and prices[i+1]<prices[i]: 
                    #print("innn",sell)
                    sell = prices[i]
                    s = 1
                    #print("sell", sell)
                    if s==1 and b==1:
                        profit = profit + (sell - buy)
                        b = 0
                        s = 0
                        #print("Profit: ",profit)

    #print("innnnnnnn",i, len(prices)-1,buy)
    if b == 1 and s == 0 and prices[n-1]>buy:
            #print("innn222  :", prices[n-1])
            sell = prices[n-1]
            s = 1
            #print("sell", sell)
            if s==1 and b==1:
                profit = profit + (sell - buy)
                b = 0
                s = 0
                #print("Profit: ",profit)                      
    return profit
if __name__ == "__main__":
    prices = [7,1,5,3,6,2]
    profit = maxProfit(prices)

    print(profit)