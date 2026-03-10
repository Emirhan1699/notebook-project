import queue
# Boş bir kuyruk tanımlıyor.

q = queue.Queue()

# 1-5 arası sayılar kuyruğa ekneliyor...
for i in range(1, 6):
    q.put(i)

print("Kuyruk öğe sayısı =", q.qsize())

# Kuyruktaki öğreler yazdırılıyor...
for i in range(q.qsize()):
    print(q.get())

print(q) # q'daki elemanların bellekteki adresini verir.
print(q.qsize())

from queue import Queue
    q = Queue(maxsize = 3) # maxsize = 3 olduğundan dolayı 3'ten fazla veri eklenemez.

print("Şu anda kuyruk öğe sayısı:", q.qsize())
q.put("Ali")
q.put("Bora")
q.put("Can")

## Kuyruk dolu mu?