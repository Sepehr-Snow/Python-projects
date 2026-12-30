pharmacy=[{"title":"acetaminophen","price":15000,"stock":20},
          {"title":"ibuprofen","price":22000,"stock":12},
          {"title":"cold medicine","price":35000,"stock":8},
          {"title":"vitamin c","price":18000,"stock":30}
]
def show():
    for i in pharmacy:
        print(i["title"])
        print()

def add():
    a=input("please enter new drug: ")
    for i in pharmacy:
        if i["title"]==a:
            print("this drug has already exists!")
            print()
            break
    else:
        b=int(input("please enter its price: "))
        c=int(input("please enter its stock: "))
        new_drug={"title":a,"price":b,"stock":c}
        pharmacy.append(new_drug)
        print("added successfully")
        print()

def remove():
    y=input("please enter drug for remove: ")
    for i in pharmacy:
        if i["title"]==y:
            pharmacy.remove(i)
            break

def search():
    z=input("please enter the drug that you wanted")
    for i in pharmacy:
        if i["title"]==z:
            print("that exists")
            print()
            break
    else:
        print("not found!")
        print()

def edit_price():
    h=input("please enter the drug that you want to edit its price: ")
    for i in pharmacy:
        if i["title"]==h:
            n=int(input("edit price: "))
            i["price"]=n
            print("edited successfully")
            print()
            break
    else:
        print("not found!")
        print()

def increase_stock():
    a=input("please enter the drug that you want to increase its stock: ")
    for i in pharmacy:
        if i["title"]==a:
            b=int(input("by how much should it increase?: "))
            i["stock"]+=b
            print("increased successfully")
            print()
            break
    else:
        print("not found!")
        print()

def sell_drug():
    a=input("please enter the drug that you want to sell it: ")
    for i in pharmacy:
        if i["title"]==a:
            b=int(input("by how much should it decrease?: "))
            if i["stock"]>=b:
                i["stock"]-=b
                break
            else:
                print("stock is less than your request")
                print()
                break
    else:
        print("not found!")
        print()

def show_out_of_stock_drugs():
    for i in pharmacy:
        if i["stock"]==0:
            print(i["title"])
            print()

def show_most_expensive_drug():
    most=pharmacy[0]
    for i in pharmacy:
        if i["price"]>most["price"]:
            most=i
    print(f"the most expensive drug is {most['title']}and its price is {most['price']}")
    print()

def calculate_value_stock():
    value=0
    for i in pharmacy:
        value+=i["price"]
    print(f"price of drugs stock: {value}")
    print()

def show_number_of_all_drugs():
    number=0
    for i in pharmacy:
        number+=i["stock"]
    print(f"number of all drugs: {number}")
    print()

while True:
    print("1:show all drugs ")
    print("2:add new drug")
    print("3:remove drug")
    print("4:search drug")
    print("5:edit price of drag")
    print("6:increase drug stock")
    print("7:sell and decrease drug stock")
    print("8:show out of stock drugs")
    print("9:show the most expensive drug")
    print("10:calculate the price of all drugs")
    print("11:show number of all drugs in pharmacy")
    print("12:exit")
    print("13:show information")
    print()
    v=int(input("choose option: "))
    if v==1:
        show()
    elif v==2:
        add()
    elif v==3:
        remove()
    elif v==4:
        search()
    elif v==5:
        edit_price()
    elif v==6:
        increase_stock()
    elif v==7:
        sell_drug()
    elif v==8:
        show_out_of_stock_drugs()
    elif v==9:
        show_most_expensive_drug()
    elif v==10:
        calculate_value_stock()
    elif v==11:
        show_number_of_all_drugs()
    elif v==12:
        exit()
    elif v==13:
        print(pharmacy)
    else:
        print("your option doesn't exist")
        break
