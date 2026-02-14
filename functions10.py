def uniq(numb):
    lis = []
    for i in numb:
        if i not in lis:
            lis.append(i)
    return lis

lis = input().split()
numbers = []
for i in lis:
    numbers.append(i)


print(uniq(numbers))