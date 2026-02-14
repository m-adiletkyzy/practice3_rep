def FarToCel(n):
    celsium = (5/9)*(n -32)
    return celsium

far = int(input())
print(FarToCel(far))