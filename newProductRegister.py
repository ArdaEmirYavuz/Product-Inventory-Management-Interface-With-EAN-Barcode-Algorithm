import barcode

products = {}
# Barkod algoritmasındaki liste indeksini takip eden sayaç
barcodeTimer = 0 
isValidPrice = False
isValidStock = False

def validatorPrice(data):
    global isValidPrice
    try:
        data = int(data)
        isValidPrice = True
    except(ValueError):
        print("Invalid input. Letters are not allowed. Please enter a number.")
        isValidPrice = False

def validatorStock(data):
    global isValidStock
    try:
        data = int(data)
        isValidStock = True
    except(ValueError):
        print("Invalid input. Letters are not allowed. Please enter a number.")
        isValidStock = False

def ProductRegister():
    global barcodeTimer
    global isValidPrice
    global isValidStock
    global products

    productBarcode = barcode.EAN_Algorithm(barcodeTimer)
    barcodeTimer +=1

    print("*".center(60,"*"))
    productName = input("Please enter your product name:")

    while(isValidPrice == False):
        productPrice = input("Please enter your product price:")
        validatorPrice(productPrice)

    while(isValidStock == False):
        productStock = input("Please enter your product stock piece:")
        print("-".center(50,"-"))
        validatorStock(productStock)

    # Bir sonraki ürün kaydında doğrulama döngülerinin çalışabilmesi için bayraklar sıfırlanıyor
    isValidStock , isValidPrice = False , False

    # Ürün bilgileri barkod numarası anahtar olacak şekilde iç içe sözlük yapısına kaydediliyor
    products[productBarcode] = {productName:{"Price" : productPrice , "Stock" : productStock}}
    
