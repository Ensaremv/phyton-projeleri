# Market deposundaki ürünler ve stok miktarları (Sözlük yapısı)
market_deposu = {
    "Ekmek": 45,
    "Elma": 120,
    "Süt": 8,
    "Peynir": 3,
    "Yumurta": 200
}

print("--- Market Deposu Durum Raporu ---\n")

# Depodaki her ürünü ve miktarını kontrol ediyoruz
for urun, miktar in market_deposu.items():
    if miktar < 10:
        print(f" KRİTİK STOK! {urun} stoğu çok azaldı! Kalan miktar: {miktar}")
    else:
        print(f" {urun}: {miktar} adet stokta mevcut.")
 
