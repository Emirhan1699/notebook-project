telefon = {"Ayşe Çalışkan": "0555 123 45 67", "Ali Can": "0544 123 45 67"}
print(telefon)

print(telefon["Ali Can"])

ara = input("Telefon numarası öğrenmek istediğiniz kişinin adını soyadını giriniz: ")
print(telefon[ara])

sozluk = {"1": "bir", "2": "iki", "3": "üç", "4": "dört", "5": "beş"}
print(sozluk)
print("Anahtarlar:", sozluk.keys())
print("Değerler:", sozluk.values())
print("Anahtar-Değer (Elemanlar) çiftleri:", sozluk.items())