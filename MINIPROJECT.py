menu={"Biriyani":150,"Friedrice":120,"Chikencurry":250,"Pannercurry":180,
      "Curdrice":80}
card={}
def show_menu():
    print("--------***Menu***--------------")
    for item,cost in menu.items():
          print(item,"=",cost)
def add_card():
    item=input("Enter Item :")
    if item in menu:
        qty=int(input("Enter Quantity"))
        if item in card:
            card[item]+=qty
        else:
            card[item]=qty
            print(item,"Added to card")
    else:
        print("item not in menu")
def remove_card():
    item=input("Remove Item:")
    if item in card:
        del card[item]
        print(item,"Removed from card")
    else:
        print("Item Is Not Found in Card")
def view():
    print("-"*60)
    print("\t\tYour orders")
    print("-"*60)
    total=0
    for item,qty in card.items():
        cost=menu[item]*qty
        total+=cost
        print(item,"x",qty,"=",cost)
    print(f'total cost of your order is :{total}')
print("-"*60)
print("\t\t WELLCOME TO MY RESTAURENT WEBPAGE")
print("-"*60)
while True:
    print("1.Show Menu")
    print("2.Add To Card")
    print("3.Remove item")
    print("4.View items")
    print("5.Exit")
    choice =int(input("Enter your opion :"))
    if choice==1:
       show_menu()
    elif choice==2:
        add_card()
    elif choice==3:
        remove_card()
    elif choice==4:
        view()
    elif choice==5:
        break
    else:
        print("Invalid Information")



























