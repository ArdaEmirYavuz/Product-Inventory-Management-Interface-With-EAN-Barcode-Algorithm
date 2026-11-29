# Üretilen barkodların tutulacağı global liste
barcodeList = []
# Barkod üretiminde kullanılacak başlangıç kök sayısı
rootNumber = 1234567

def EAN_Algorithm(timer):
    global barcodeList
    global rootNumber
    
    # Oluşturulacak nihai barkodu tutacak
    barcode = None
    
    # Ağırlıklı basamak toplamını tutacak
    total = 0
    
    # Basamak sırasının tek/çift olduğunu takip edecek sayaç
    periotTimer = 1
    
    # Kök sayının tersten sıralanmış basamaklarını tutacak liste
    rootNumberList = []

    # Kök sayının basamaklarını sağdan sola (sondan başa) doğru listeye ekleyen döngü
    for number1 in range(1 , len(str(rootNumber)) + 1):
        rootNumberList.append(str(rootNumber)[-number1])

    # Tersten sıralanmış basamaklar üzerinde EAN ağırlıklandırma (3 ve 1 ile çarpma) işlemi
    for number2 in rootNumberList:
        if(periotTimer % 2 == 1):
            total = total +int(number2) * 3
            periotTimer += 1
            continue
        elif(periotTimer % 2 == 0):
            total = total + int(number2) * 1
            periotTimer +=1
            continue

    # Toplamı 10'un katına tamamlamak için geçici bir değişkene kopyalanıyor
    tempTotal = total

    # tempTotal, 10'a tam bölünene kadar 1 artırılıyor
    while(tempTotal % 10 != 0):
        tempTotal += 1

    # Tamamlanan sayı ile asıl toplam arasındaki fark kontrol basamağını (son haneyi) verir
    lastDigit = tempTotal - total
    
    # Birleştirme işlemi için kontrol basamağı ve kök sayı string (metin) tipine çevriliyor
    lastDigit = str(lastDigit)
    rootNumber = str(rootNumber)
    
    # Kök sayı ile kontrol basamağı birleştirilerek barkod oluşturuluyor
    barcode = rootNumber + lastDigit
    barcodeList.append(barcode)
    
    # Bir sonraki barkod üretimi için kök sayı tekrar tam sayıya çevrilip 1 artırılıyor
    rootNumber = int(rootNumber) + 1

    return barcodeList[timer]

            






