arr = [6, 8, 6.7, 3.4, 9.565]
new_arr = list(map(lambda m: m*2, arr))
print(new_arr)


arr_1 = ["hello", "apple", "67", "balerinacappucina"]
new_arr = list(map(lambda x: len(x), arr_1))
print(new_arr)


arr = [-6, 8, 9, 0, -45, 34, 78, 32, -15]
arr.sort(key=lambda x: abs(x))
print(arr)

arr = [34, 95, 54, 35, 31, 85, 52]
arr.sort(key=lambda x: (x%10, x))
print(arr)


