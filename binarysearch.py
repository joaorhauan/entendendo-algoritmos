

def binary_search(list, item):
    low = 0
    high = len(list) - 1

    while low <= high:
        middle = (low + high) // 2
        guess = list[middle]

        if guess == item:
            return middle
        elif guess > item:
            high = middle - 1
        else:
            low = middle + 1

    return None

print(binary_search([1,2,3,4,5,6,7,8,9], 3)) # 2
print(binary_search([1,3,6,7,8], 5)) # None
