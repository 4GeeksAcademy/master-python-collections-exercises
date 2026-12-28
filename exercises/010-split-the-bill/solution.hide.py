def split_bill(coins, people):
    return coins // people, coins % people


each, left = split_bill(50, 3)
print(f"Each pays {each}, and {left} are left")
