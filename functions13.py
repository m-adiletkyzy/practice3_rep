import random
flag = True
cnt = 0
def game(n, x):
    global cnt
    if n > x:
        print('Your guess is too high.')
        cnt +=1
       

    elif n < x:
        print('Your guess is too low.')
        cnt +=1
        
    elif n == x:
        global flag
        flag = False

        print(f"Good job, {name} ! You guessed my number in {cnt} guesses!")
       

x = random.randint(1, 20)
print("Hello! What is your name?")
global name
name = input()

print(f"Well, {name}, I am thinking of a number between 1 and 20.")

while(flag):
    print("Take a guess.")
    num = int(input())
    game(num, x)



    