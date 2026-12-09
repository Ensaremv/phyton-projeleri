,# Oyun türünü belirleyelim
oyun_turu = "RPG"

# if-elif-else yapısı ile oyun türüne göre mesaj yazdıralım
if oyun_turu == "RPG":
    print("Karakterini yarat ve destansı bir maceraya atıl!")
elif oyun_turu == "FPS":
    print("Nişan al ve reflekslerini konuştur!")
elif oyun_turu == "Strateji":
    print("Ordularını yönet ve haritayı fethet!")
elif oyun_turu == "Spor":
    print("Sahaya çık ve takımını şampiyon yap!")
else:
    print("Harika bir oyun türü, iyi eğlenceler!")
 
