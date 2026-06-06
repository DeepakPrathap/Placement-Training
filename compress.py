str1 = "aaaaaaaabbbbbbbbbcccccccc"

i = 0
str2 = ""

while i < len(str1):
    count = 1

    while i + count < len(str1) and str1[i] == str1[i + count]:
        count += 1

    str2 += str1[i] + str(count)
    i += count

print(str2)