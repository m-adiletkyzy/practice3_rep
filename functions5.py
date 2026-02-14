from itertools import permutations
def perm():
    x=input()
    y=permutations(x)
    for i in y:
        print(''.join(i))
perm()     