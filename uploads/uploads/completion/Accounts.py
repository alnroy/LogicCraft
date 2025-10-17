from datetime import datetime
dt=datetime.now()
user=[]
user.append({"id":0,"Username":"admin","Password":"admin"})
log=[]
id=0
amount=0
logid=0
def createuser():
    global id
    id=id+1
    print("Create user")
    print("============")
    dr={"id":id,
        "Username":input("Enter the Username : "),
        "Password":input("Enter the Password : "),
        "amount":amount
        }
    user.append(dr)
    print("User Created")


def adminhome():
    while True:
        print("\n1.Add User \n2.View User \n3.Logout \n4.Exit \n")
        choice=int(input("Enter Option : "))
        match choice:
            case 1:
                createuser()
            case 2:
                view()
            case 3:
                login()
            case 4:
                exit()
            case _:
                print("Enter a valid Option")

def userhome():
    while True:
        print("\n1.Deposit \n2.Withdraw \n3.View Balance \n4.Update Password \n5.Transaction History \n6.Logout \n7.Exit \n")
        choice=int(input("Enter Option : "))
        match choice:
            case 1:
                deposit()
            case 2:
                withdraw()
            case 3:
                print("Balance : ",user[logid]["amount"])
            case 4:
                user[logid]["password"]=input("Enetr new password : ")
                print("Password Updated Sucessfully \n")
            case 5:
                for i in log:
                    print(i)
            case 6:
                log.clear()
                login()
            case 7:
                return False
            case _:
                print("Enter a valid Option")

def view():
    for i in user:
        print("")
        for key, value in i.items():
            print(key,":",value)

def deposit():
    print("Deposit")
    print("========")
    credit=int(input("Enter the amount : "))
    user[logid]["amount"]+=credit
    log.append("{}   value Credited  +{}".format(dt,credit))

def withdraw():
    print("Withdraw")
    print("=========")
    debit=int(input("Enter the amount : "))
    user[logid]["amount"]-=debit
    log.append("{}   value Debited  -{}".format(dt,debit))
    
def login():
    global logid
    print("Login")
    print("=======")
    print("Enter the User details")
    a=input("Enter Username : ")
    b=input("Enter Password : ")
    if a==user[0]["Username"] and b==user[0]["Password"]:
        adminhome()
    else:
        for i in user:
            if a==i["Username"] and b==i["Password"]:
                logid=i["id"]
                userhome()
    
login()       
