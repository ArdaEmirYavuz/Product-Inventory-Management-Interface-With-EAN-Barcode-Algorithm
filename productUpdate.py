import newProductRegister

# Girilen barkod verisinin sadece rakamlardan oluşup oluşmadığını kontrol eden fonksiyon
def Validator(data):
    if(data.isdecimal() == True):
        return True
    else:
        return False

# Girilen fiyat ve stok verilerinin sadece rakamlardan oluşup oluşmadığını kontrol eden fonksiyon
def PriceAndStockValidator(data):
    if(data.isdecimal() == True):
        return True
    else:
        return False

# Kayıtlı bir ürünün fiyat veya stok bilgisini güncelleyen ana fonksiyon
def ProductUpdate():
    while(True):
        print("-".center(50,"-"))
        productBarcode = input("Please enter the barcode number you wish to update:")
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

    #barkod --> ürün adı --> stok yada fiyat alt dizinleri şeklinde kök dizinden başlayarak ilerleyen veri yapısında sorgu işlemi
    barcodeDict = newProductRegister.products[productBarcode] 
    productName = list(barcodeDict.keys())[0]                   
    priceAndStockDict = barcodeDict[productName] 
   
    # Kullanıcıdan fiyat mı yoksa stok mu güncelleyeceği bilgisi alınır
    while(True):
        userChoice = input("Which choice you want to update ? (CHOİCES | PRICE , STOCK )")
        if(userChoice.upper() not in ["STOCK" , "PRICE"]):
            print("Please enter a valid choice!")
            continue
        else:
            break
    
    if(userChoice.upper() == "PRICE"):
        while(True):
            priceValue = input("Please enter your product price:")
            concl2 = PriceAndStockValidator(priceValue)
            if(concl2 == True):
                break
            else:
                print("Invalid input. Letters are not allowed. Please enter a number.")
                print("*".center(60,"*"))
        
        priceAndStockDict["Price"] = priceValue


    elif(userChoice.upper() == "STOCK"):
        while(True):
            stockValue = input("Please enter your product stock:")
            concl3 = PriceAndStockValidator(stockValue)
            if(concl3 == True):
                break
            else:
                print("Invalid input. Letters are not allowed. Please enter a number.")
                print("*".center(60,"*"))
        
        priceAndStockDict["Stock"] = stockValue
        
        
