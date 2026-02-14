def solve(nheads,nlegs):
    rab = (nlegs - 2 * nheads)//2
    chi = nheads - rab

    print(f"The number of chickens is {chi}\nThe number of rabbits is {rab}")
    
nh = int(input())# Number of heads
nl = int(input())# Number of legs

solve(nh, nl)