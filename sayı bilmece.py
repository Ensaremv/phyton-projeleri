import random

# Bilgisayar 1 ile 100 arasında rastgele bir sayı seçiyor
hedef_sayi = random.randint(1, 100)
tahmin_hakki = 7

print("--- SAYI BİLMECE OYUNU ---")
print("1 ile 100 arasında bir sayı tuttum. Bunu bulmak için 7 hakkın var!\n")

# Oyuncuya test etmek için örnek bir tahmin değeri verelim
# Gerçek kullanımda bu değer kullanıcıdan 'input()' ile alınabilir.
ornek_tahminler = [50, 75, 60]
hak_sayaci = 0

for tahmin in ornek_tahminler:
    hak_sayaci += 1
    print(f"{hak_sayaci}. Tahminin: {tahmin}")
    
    if tahmin == hedef_sayi:
        print(f" Tebrikler! {hak_sayaci}. denemede sayıyı doğru tahmin ettin!")
        break
    elif tahmin < hedef_sayi:
        print("Daha büyük bir sayı tahmin etmeliydin.\n")
    else:
        print(" Daha küçük bir sayı tahmin etmeliydin.\n")

if tahmin != hedef_sayi:
    print(f"Oyun bitti! Doğru sayı: {hedef_sayi} idi. Bir dahaki sefere bol şans!")
 
