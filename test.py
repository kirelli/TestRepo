def topla(a, b):
    return a + b
 
def bol(a, b):
    if b == 0:
        return "Hata: Sıfıra bölme hatası!"
    return a / b
 
print("Toplam:", topla(5, 3))
print("Bolum:", bol(10, 0))
