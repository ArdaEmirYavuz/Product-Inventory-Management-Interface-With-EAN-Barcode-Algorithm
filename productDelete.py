import newProductRegister

# Girilen barkod verisinin sadece rakamlardan oluşup oluşmadığını kontrol eden fonksiyon
def Validator(data):
    if(data.isdecimal() == True):
        return True
    else:
        return False

def ProductDelete():
    while(True):
        print("-".center(50,"-"))
        productBarcode = input("Please enter the barcode number you wish to delete:")
        concl1 = Validator(productBarcode)
        if(concl1 == True):
            pass
        elif(concl1 == False):
            print("Invalid input. Letters are not allowed. Please enter a number.")
            print("*".center(60,"*"))
            continue

        # Girilen barkodun kayıtlı ürünler sözlüğünde (products) olup olmadığı kontrol edilir
        control = newProductRegister.products.get(productBarcode , False)
        if(control == False):
            print("Barcode number not founded! Please enter a valid barcode number")
            continue
        else:
            break
    newProductRegister.products.pop(productBarcode)
    return "Your product deleted successfully."
