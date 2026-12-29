password="s1234"
chance=3
for i in range(1,4):
    a=input("enter password: ")
    if a==password:
        print("successful login")
        break
    else:
        chance-=1
        if chance!=0:
            print(f"{chance} chances")
        elif chance==0:
            print("Your account has been blocked due to an unsuccessful login attempt.")
