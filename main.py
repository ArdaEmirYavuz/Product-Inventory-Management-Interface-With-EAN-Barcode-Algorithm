import newProductRegister
import productQuery
import productUpdate
import productDelete
print("Welcome to product interface.".center(50,"-"))

while(True):
    print("1) New Product Register\n2)Product Query\n3)Product Update\n4)Product Delete")
    print()
    choice = input("Please select an option , to quit enter 'q' button:")
    if(choice not in ["1" ,"2" , "3" , "4" ,"q"]):
        print("Your selection must be between 1 and 4.")
        print("-".center(50,"-"))
        continue
    else:
        if(choice == "1"):
            newProductRegister.ProductRegister()
            continue
        elif(choice == "2"):
            concl1 = productQuery.ProductQuery()
            print(concl1)
            continue
        elif(choice == "3"):
            productUpdate.ProductUpdate()
            continue
        elif(choice == "4"):
            productDelete.ProductDelete()
        elif(choice in ["q" , "Q"]):
            print("Closing...")
            break
