# Öğrenci Bilgileri ve Notlar
ogrenci_adi = "ensar"
vize_notu = 65
final_notu = 75

# Ortalama Etki Oranları (Vize %40, Final %60)
vize_etki_orani = 0.40
final_etki_orani = 0.60
gecme_notu = 50

print(f"Öğrenci: {ogrenci_adi}")
print(f"Vize Notu: {vize_notu} (Etki: %40)")
print(f"Final Notu: {final_notu} (Etki: %60)\n")

# --- 1. ADIM: Dönem Sonu Notunu Hesaplama ---
donem_sonu_notu = (vize_notu * vize_etki_orani) + (final_notu * final_etki_orani)
print(f"Hesaplanan Dönem Sonu Notu: {donem_sonu_notu}")

# --- 2. ADIM: Geçme/Kalma Durumunu ve Harf Notunu Belirleme ---
if donem_sonu_notu >= gecme_notu:
    print("Durum: BAŞARILI (Dersi Geçtiniz!)")
    
    # Harf Notu Belirleme
    if donem_sonu_notu >= 90:
        harf_notu = "AA"
    elif donem_sonu_notu >= 80:
        harf_notu = "BA"
    elif donem_sonu_notu >= 70:
        harf_notu = "BB"
    elif donem_sonu_notu >= 60:
        harf_notu = "CB"
    else:
        harf_notu = "CC"
    
    print(f"Harf Notu Dereceniz: {harf_notu}")
else:
    print("Durum: BAŞARISIZ (Dersten Kaldınız.)")
    print("Harf Notu Dereceniz: FF")

