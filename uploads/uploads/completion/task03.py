#Create a password validation using string

##Minimum conditions Required 

##1) one upper
##2) one lower
##3) one symbol
##4) one number
##5) min 8 characters

#taking the password from user
password = input("Enter the passoword : " )

#initializing the values
upper = 0
lower = 0
symbol = 0
numbers = 0
characters = 0

#checking the values if it is in the password
for i in password:
    if i in "QWERTYUIOPASDFGHJKLZXCVBNM":
        upper = upper + 1
    elif i in "qwertyuiopasdfghjklzxcvbnm":
        lower = lower + 1
    elif i in "!@#$%^&*()_+/*~`,<>.?/\|][}{":
        symbol = symbol + 1
    elif i in "1234567890":
        numbers = numbers + 1
    else:
        pass

#printing the numbers or amount of values
print("Upper : ",upper)
print("Lower : ",lower)
print("Symbol : ",symbol)
print("Numbers : ",numbers)
print("Special characters : ",len(password))

#printing if the password is strong or weak

if upper >= 1 and lower >= 1 and symbol >= 1 and numbers >= 1 and len(password) >= 6:
    print("The password is Strong!")
else:
    print("The passowrd is weak!!!!!!!")
