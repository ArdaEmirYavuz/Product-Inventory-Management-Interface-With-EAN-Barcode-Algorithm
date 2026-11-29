import newProductRegister
isValidBarcode = False
isQueryPositive = False

def validatorBarcode(data):
    global isValidBarcode

    if(data.isdecimal() == True):
        if(len(data) > 7):
            isValidBarcode = True
        else:
            print("*".center(60,"*"))
            print("Barcode number must be higher than 7!")
            print("*".center(60,"*"))
            isValidBarcode = False
    else:
        print("*".center(60,"*"))
        print("Barcode number must be include numbers not letters!")
        print("*".center(60,"*"))

# Barkod numarasına göre ürün adı ve stok bilgisini sorgulayan fonksiyon   
def ProductQuery():
    products = newProductRegister.products
    global isValidBarcode
    global isQueryPositive
    isQueryPositive = False
    
    while(isValidBarcode == False):
        print("*".center(60,"*"))
        barcode = input("Please enter a barcode number:")
        validatorBarcode(barcode)

    # Bir sonraki sorgu işleminde döngünün tekrar çalışması için bayrak sıfırlanıyor
    isValidBarcode = False

    # Girilen barkod sözlükte aranıyor; bulunamazsa varsayılan hata metni atanıyor(get metodu kullanıldı.)
    nameDict = products.get(barcode , "Barcode number not founded!")
    
    if(nameDict == "Barcode number not founded!"):
            return "Barcode number not founded!"
    else:
        isQueryPositive = True
        # Barkoda ait alt sözlüğün anahtarları (ürün adı) alınıyor
        name = nameDict.keys()
        # Anahtar görünümü listeye çevrilip ilk eleman olan ürün adı seçiliyor
        name = list(name)[0]
        # Ürün adına ait fiyat ve stok bilgilerini içeren sözlük alınıyor
        stockAndPriceDict = nameDict.get(name)
        # Sözlük içinden "Stock" (stok) değeri çekiliyor
        stock = stockAndPriceDict.get("Stock")   
        # Ürün adı ve stok bilgisi alt alta formatlanarak döndürülüyor
        return """Product Name:{}\nProduct Stock:{}\n************************************************************""".format(name,stock)
