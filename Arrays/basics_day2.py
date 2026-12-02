#smallest ina  array
prices = [7, 1, 5, 3, 6, 4]
low = prices[0]
for p in prices:
    if p < low:
        low = p
print(low, end=" ")
print()
#best time to buy and sell Case 1 : brute force
arr = [7, 1, 5, 3, 6, 4]
best = 0
for i in range(len(arr)):
    for j in range ( i+1, len(arr)):
        profit = arr[j] - arr[i]
        if best < profit:
            best = profit
print(best)

#best time to buy and sell Case 2 arr = [7, 6, 4, 3, 1] : brute force
arr_2 =  [7, 6, 4, 3, 1]
best_2 = 0
for i in range(len(arr_2)):
    for j in range (i+1, len(arr_2)):
        profit_2 = arr_2[j] - arr_2[i]
        if best_2 < profit_2 :
            best_2 = profit_2 
print(best_2)
print()

#using function :  
def maxProfit(prices):
    low = prices[0]
    best_new =0
    for p in prices :
        if p < low :
            low = p
        else:
            a = p - low
            if a > best_new :
                best_new = a
    return best_new
print(maxProfit([7, 1, 5, 3, 6, 4]))
print(maxProfit([7, 6, 4, 3, 1])) 