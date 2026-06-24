def USD_to_UAH(amount : float, rate: float, fee_percentage : float=0):
    return amount * rate * (1-fee_percentage/100)


def UAH_to_USD(amount : float, rate: float, fee_percentage : float=0):
    return amount/rate * (1-fee_percentage/100)


print(UAH_to_USD(1000, 45))
print(USD_to_UAH(45, 4.5, 10))