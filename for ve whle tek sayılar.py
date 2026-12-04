# --- 1. KISIM: FOR DÖNGÜSÜ İLE SAYI TARAMA ---
# Hedef: 1 ile 20 arasındaki tek sayıları bulmak ve toplamını hesaplamak

tek_sayilarin_toplami = 0

print("1 ile 20 arasındaki tek sayılar taranıyor...")
for sayi in range(1, 21):
    if sayi % 2 != 0:  # Sayı ikiye tam bölünmüyorsa tektir
        print(f"Bulunan Tek Sayı: {sayi}")
        tek_sayilarin_toplami += sayi

print(f"Bulunan tüm tek sayıların toplamı: {tek_sayilarin_toplami}\n")

# --- 2. KISIM: WHILE DÖNGÜSÜ İLE HEDEF BULMA ---
# Hedef: Bir sayıdan başlayarak, toplam limitimiz olan 100'ü aşana kadar sayıları toplamak

toplam_bakiye = 0
eklenecek_sayi = 10
adim_sayisi = 0

print("Hedef toplama (100) ulaşana kadar döngü çalışıyor...")
while toplam_bakiye < 100:
    toplam_bakiye += eklenecek_sayi
    adim_sayisi += 1
    print(f"{adim_sayisi}. Adım: Toplama {eklenecek_sayi} eklendi. Güncel Toplam: {toplam_bakiye}")
    eklenecek_sayi += 5  # Her adımda eklenecek sayıyı 5 artırıyoruz

print(f"\nHedeften büyük veya eşit bir sayıya ulaşıldı! Sonuç: {toplam_bakiye} ({adim_sayisi} adımda ulaşıldı)")

