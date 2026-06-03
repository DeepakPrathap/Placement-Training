lst = [1, 2, 3, 4, 5]

# Use two-pointer technique to reverse in-place
i = 0
j = len(lst) - 1
while i < j:
    lst[i], lst[j] = lst[j], lst[i]
    i += 1
    j -= 1

print(lst)
