#Write a program that checks if a given string is a palindrome

#Eg: MALAYALAM

string = input("Enter the string to check : ")
#reversing string
re_string = string[::-1]

#checking it's pallindrome or not
if string == re_string:
    print(f"{string} is a pallindrome ")
else:
    print(f"{string} is not a pallindrome ")
