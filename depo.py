# Başlangıç Değişkenleri (Fonksiyon/Sınıf Yok)
hesap_sahibi = "Ahmet Yılmaz"
bakiye = 1000.0

print(f"Sayın {hesap_sahibi}, {bakiye} TL bakiye ile depo hesabınız başarıyla açılmıştır.\n")

# --- 1. İŞLEM: Para Yatırma (500 TL) ---
yatilacak_miktar = 500
if yatilacak_miktar > 0:
    bakiye += yatilacak_miktar
    print(f"Hesabınıza {yatilacak_miktar} TL yatırıldı.")
    print(f"Güncel Bakiyeniz: {bakiye} TL\n")
else:
    print("Geçersiz miktar!\n")

# --- 2. İŞLEM: Para Çekme (200 TL) ---
cekilecek_miktar = 200
if cekilecek_miktar <= 0:
    print("Geçersiz miktar!\n")
elif cekilecek_miktar > bakiye:
    print(f"Yetersiz bakiye! En fazla {bakiye} TL çekebilirsiniz.\n")
else:
    bakiye -= cekilecek_miktar
    print(f"Hesabınızdan {cekilecek_miktar} TL çekildi.")
    print(f"Güncel Bakiyeniz: {bakiye} TL\n")

# --- 3. İŞLEM: Yetersiz Bakiye Denemesi (2000 TL) ---
cekilecek_miktar = 2000
if cekilecek_miktar <= 0:
    print("Geçersiz miktar!\n")
elif cekilecek_miktar > bakiye:
    print(f"Yetersiz bakiye! En fazla {bakiye} TL çekebilirsiniz.\n")
else:
    bakiye -= cekilecek_miktar
    print(f"Hesabınızdan {cekilecek_miktar} TL çekildi.")
    print(f"Güncel Bakiyeniz: {bakiye} TL\n")


