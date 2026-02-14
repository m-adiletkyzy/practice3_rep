def rev(li):
    lis = li
    for i in range(len(li) - 1, -1, -1):
        print(li[i] , end  = ' ')


str = input().split()
rev(str)