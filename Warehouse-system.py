products_list=[{"name":"milk","price":20,"count":6,"category":"drink"},
             {"name":"meat","price":200,"count":16,"category":"protein"},
             {"name":"bread","price":10,"count":60,"category":"bakery"},
             {"name":"apple","price":15,"count":40,"category":"friut"}]
def products():
    p=[]
    for i in products_list:
        p.append(i["name"])
    print(p)
    print()

def add():
    a=input("enter the new product that you want to add it: ")
    for i in products_list:
        if i["name"]==a:
            print("this product exists")
            print()
            break
    else:
        b=int(input("enter its price: "))
        c=int(input("enter its count: "))
        d=input("enter its category: ")
        i={"name":a,"price":b,"count":c,"category":d}
        products_list.append(i)
        print("this product added")

def remove():
    a=input("which product do you want to remove it?: ")
    for i in products_list:
        if i["name"]==a:
            products_list.remove(i)
            print("removed successfully!")
            print()
            break
    else:
        print("this product doesn't exist")
        print()

def search():
    a=input("which product do you want to remove it?: ")
    for i in products_list:
        if i["name"]==a:
            print(i)
            print()
            break
    else:
        print("this product doesn't exist")
        print()

def edit_price():
    a=input("which product do you want to remove it?: ")
    for i in products_list:
        if i["name"]==a:
            b=int(input("edit its price: "))
            i["price"]=b
            print(f"{a} price edited")
            print()
            break
    else:
        print("this product doesn't exist")
        print()

def increase_product_count():
    a=input("enter the product that you want to increase its count: ")
    for i in products_list:
        if i["name"]==a:
            b=int(input("by how much should it increase?: "))
            i["count"]+=b
            print("it was increased")
            print()
            break
    else:
        print("this product doesn't exist")
        print()

def decrease_product_count():
    a=input("enter the product that you want to decrease its count: ")
    for i in products_list:
        if i["name"]==a:
            b=int(input("by how much should it decrease?: "))
            if i["count"]>=b:
                i["count"]-=b
                print("it was decreased")
                print()
                break
            else:
                print("unavailable!")
                break
    else:
        print("this product doesn't exist")
        print()

def less_than_5():
    o=[]
    g=False
    for i in products_list:
        if i["count"]<5:
            o.append(i["name"])
            g=True
    if g==True:
        print(o)
        print()

def show_out_of_count():
    o=[]
    g=False
    for i in products_list:
        if i["count"]==0:
            o.append(i["name"])
            g=True
    if g==True:
        print(o)
        print()
    else:
        print("nothing...")

def most_expensive_product():
    most=products_list[0]
    for i in products_list:
        if i["price"]>most["price"]:
            most=i
    print(f"{most["name"]} is the most expensive product and its price is {most["price"]}")
    print()

def calculate_the_total_value_of_the_inventory():
    total=0
    for i in products_list:
        total+=i["price"]*i["count"]
    print(f"the total value of inventory is {total}")
    print()

def the_number_of_all_products():
    total=0
    for i in products_list:
        total+=i["count"]
    print(f"the number of all products is {total}")
    print()

def exit_():
    exit()

while True:
    print("1:show all products")
    print("2:add new product")
    print("3:remove product")
    print("4:search")
    print("5:edit product price")
    print("6:increase product count")
    print("7:decrease product count")
    print("8:show the products that their count is less than 5")
    print("9:show the products that their count is 0")
    print("10:show the most expensive product")
    print("11:calculate total value of the inventory")
    print("12:show number of all products")
    print("13:exit")
    print()
    c=int(input("choose an option: "))
    if c==1:
        products()
    elif c==2:
        add()
    elif c==3:
        remove()
    elif c==4:
        search()
    elif c==5:
        edit_price()
    elif c==6:
        increase_product_count()
    elif c==7:
        decrease_product_count()
    elif c==8:
        less_than_5()
    elif c==9:
        show_out_of_count()
    elif c==10:
        most_expensive_product()
    elif c==11:
        calculate_the_total_value_of_the_inventory()
    elif c==12:
        the_number_of_all_products()
    elif c==13:
        exit_()
    else:print("wrong option")
    break
