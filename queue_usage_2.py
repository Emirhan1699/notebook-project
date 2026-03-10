from queue import Queue
q = Queue(maxsize = 3) # maxsize = 3 olduğundan dolayı 3'ten fazla veri eklenemez.

print("Şu anda kuyruk öğe sayısı:", q.qsize())
q.put("Ali")
q.put("Bora")
q.put("Can")

import queue
## ÖNCELİK KUYRUĞU
# YAŞA GÖRE
öncelik_kuyruk = queue.PriorityQueue()
for i in range(3):
    isim = input("Adı soyadı giriniz: ")
    dy = int(input("Doğum yılını giriniz: "))
    yas = 2024 - dy
    öncelik_kuyruk.put((yas, isim))

print("Yaşa göre sıralı:")
for i in range(öncelik_kuyruk.qsize()):
    print(öncelik_kuyruk.get())