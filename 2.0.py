"""
ALGORİTMA AÇIKLAMASI:
Bu fonksiyonda "Exponentiation by Squaring" (Kare Alarak Üs Bulma) algoritması kullanılmıştır.
Klasik yöntemde base^exp işlemini bulmak için sayıyı 'exp' defa kendisiyle çarparız. 
Ancak bu yöntemde üssü sürekli ikiye böleriz:
- Eğer üs ÇİFT ise: base^exp = (base^(exp/2)) * (base^(exp/2))
- Eğer üs TEK ise: base^exp = base * base^(exp-1)

ZAMAN KARMAŞIKLIĞI (BIG-O) ANALİZİ:
Klasik yöntem: O(n) -> Üs kadar adım çalışır (Örn: üs 1024 ise 1024 çarpım yapılır).
Bu yöntem (Fast Power): O(log n) -> Üs her adımda yarıya iner. 
(Örn: üs 1024 ise log2(1024) = 10 adımda sonuca ulaşılır).
Bu, özellikle çok büyük üslerde devasa bir performans artışı sağlar.
"""

def fast_power(base, exp):
    """
    base^exp değerini O(log exp) zamanda hesaplar.
    """
    # Kenar Durumu 1: Üs 0 ise sonuç her zaman 1'dir.
    if exp == 0:
        return 1
    
    # Kenar Durumu 2: Üs 1 ise sonuç tabanın kendisidir.
    if exp == 1:
        return base
        
    # Exponentiation by Squaring Mantığı
    # Eğer üs çift ise:
    if exp % 2 == 0:
        # DİKKAT: Fonksiyonu iki kere çağırmak yerine bir kere çağırıp bir değişkene atıyoruz.
        # Eğer return fast_power(...) * fast_power(...) yapsaydık algoritma yine O(n) olurdu!
        yarim = fast_power(base, exp // 2)
        return yarim * yarim
        
    # Eğer üs tek ise:
    else:
        # Üssü bir azaltarak çift sayıya dönüştürür ve tabanla çarparız.
        return base * fast_power(base, exp - 1)



# SENARYOLAR
if __name__ == "__main__":
    print("Fast Power Testleri Başlıyor")
    
    testler = [
        (2, 10, 1024),         # Test 1: Klasik pozitif çift üs
        (3, 3, 27),            # Test 2: Klasik pozitif tek üs
        (5, 0, 1),             # Test 3: Kenar durum -> Üs 0
        (10, 1, 10),           # Test 4: Kenar durum -> Üs 1
        (2.5, 2, 6.25),        # Test 5: Float (ondalıklı) taban
        (1, 1000, 1),          # Test 6: Taban 1, büyük üs
        (0, 5, 0),             # Test 7: Taban 0
        (-2, 3, -8),           # Test 8: Negatif taban, tek üs
        (-2, 4, 16),           # Test 9: Negatif taban, çift üs
        (7, 5, 16807),         # Test 10: Rastgele sayı
        (2, 100, 98897988789887) # Test 11: Çok büyük üs testi (Performans)
    ]
    
    basarili_test = 0
    for i, (taban, us, beklenen) in enumerate(testler, 1):
        sonuc = fast_power(taban, us)
        durum = "BAŞARILI" if sonuc == beklenen else "BAŞARISIZ"
        
        if durum == "BAŞARILI":
            basarili_test += 1
            
        print(f"Test {i:02d}: {taban}^{us} = {sonuc} | Beklenen: {beklenen} -> {durum}")
        
    print("-" * 40)
    print(f"Sonuç: {len(testler)} testin {basarili_test} tanesi başarılı.")