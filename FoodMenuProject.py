print("!!Food Menu!!")
def menu():
    print("1.Tray1 (Snacks)")
    print("2.Tray2 (Beverages)")
    print("3.Tray3 (Chocolates)")
    print("4.Exit..")
    options(option)

    
def options(option):
    if(option==1):
        print("a. Lays  25rs")
        print("b. Uncle Chips   10rs")
        print("c. Kurkure    30rs")
    elif(option == 2):
        print("a. Tea  20rs")
        print("b. Cold Coffee   100rs")
        print("c. Cold Drink  80rs")
    elif(option == 3):
        print("a. Silk  250rs")
        print("b. Kitkat   80rs")
        print("c. Crispallo  50rs")
    else:
        print("Invalid option")
    option2 = str(input("choose an item : "))
    Stay(option)

def Stay(option):
    stay = input("Want to stay on same Tray (yes/no): ")
    if stay=="yes":
        print(options(option))
        return
    else:
        print(menu())
        option = int(input("Select a Tray :  "))
        options()   


while True:

    menu()
    option = int(input("Select a Tray :  "))

    if option == 4:
        break

    select = options(option)
    Stay(option)

    
print("Thanks for ordering...!!")
    





