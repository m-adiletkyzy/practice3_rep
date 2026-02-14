def isPrime(n):
    for i in range(2,n):
        if n % i == 0:
            return False
        else:
            continue
    return True

def  LisPrime(li, num):
    ans = []
    cnt = 0
    for i in range(num):
        if isPrime(li[i]):
            ans.insert(cnt, li[i])
            cnt +=1
    return ans




h = int(input())
lists = []
for i in range(h):
    x = int(input())
    lists.insert(i, x)

print(LisPrime(lists, h))