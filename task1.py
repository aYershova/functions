

def net_profit(revenue : float|int, fixed_cost: float|int, tax_rate:int = 18):
    if revenue < fixed_cost:
        return revenue - fixed_cost
    return (revenue - fixed_cost)-((revenue - fixed_cost)*(tax_rate/100))

revenue = 500000
fixed_cost = 350000
print(net_profit(revenue, fixed_cost))


data = [[15000, 10000], [10000, 7000], [30000, 40000], [5000, 7000]]

for month in data:
    print(net_profit(month[0], month[1]), net_profit(month[0], month[1], 20))