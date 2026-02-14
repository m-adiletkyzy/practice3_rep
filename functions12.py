def is_Pal(str):
    str2 = str[::-1]

    if (str2 == str):
        return True
    else:
        return False
    
word = input()
if(is_Pal(word)):
    print("Is Palindrome")
else:
    print("Is not a palindrome")