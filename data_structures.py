def bos_kuyruk_olustur():
    return []

def kuyruk_bos_mu(kuyruk):
    return len(kuyruk) == 0

def kuyruga_ekle(kuyruk, eleman):
    kuyruk.append(eleman)

def kuyruk_dolu_mu(kuyruk, max_boyut):
    return len(kuyruk) >= max_boyut

def kuyruk_eleman_sayisi(kuyruk):
    return len(kuyruk)

kuyruk = bos_kuyruk_olustur()

kuyruga_ekle(kuyruk, 10)
print(f"Oluşturulan Yeni Kuyruk:", kuyruk)
kuyruga_ekle(kuyruk, 20)
print(f"Oluşturulan Yeni Kuyruk:", kuyruk)

print("Eleman sayısı:", kuyruk_eleman_sayisi(kuyruk))
print("Kuyruk boş mu?\n", kuyruk_bos_mu(kuyruk))
print("Kuyruk dolu mu?\n", kuyruk_dolu_mu(kuyruk, 2))
