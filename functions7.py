def cont(li):
    flag = False
    for i in range(0, len(li) -1 ):
        if li[i] == 3 and li[i+1] == 3 :
            flag = True
            return flag
    return flag


n = int(input())
num = []
for i in range(n):
    x = int(input())
    num.insert(i, x)

if(cont(num)):
    print("True")
else:
    print("False")