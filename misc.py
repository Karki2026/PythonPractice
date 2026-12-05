numbers = [1, 2, 3, 2, 4, 5, 1]
duplicates = []
unique_numbers = []
for num in numbers:
    if num in unique_numbers:
        if num not in duplicates:
            duplicates.append(num)
    else:
        unique_numbers.append(num)
print (duplicates)