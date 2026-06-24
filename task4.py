# raw_salaries = ["  1500", "2300 ", "  1850  ", "4000"]
# salaries_new = list(map(lambda x: int(x.strip()),raw_salaries))
# print(salaries_new)

transfers = [50, 1500, 3200, 15, 25000, 400, 31000]

right_transfers = list(filter(lambda x: x<100 or x>2000, transfers))
print(right_transfers)