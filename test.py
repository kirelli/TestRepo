def topla(a, b):
    return a + b
 
def bol(a, b):
    if b == 0:
        return "Hata: Sıfıra bölme hatası!"
    return a / b


def testMobil():
    print("Mobil test çalıştırılıyor...")

 
print("Toplam:", topla(5, 3))
print("Bolum:", bol(10, 0))
testMobil()
