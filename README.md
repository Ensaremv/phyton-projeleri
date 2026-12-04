import random

hedef_sayi = random.randint(1, 50)
toplam_hak = 5

print(f"1 ile 50 arasında bir sayı tuttum. {toplam_hak} hakkınız var!")

kazandi = False
for hak in range(1, toplam_hak + 1):
    tahmin = int(input(f"{hak}. Tahmininiz: "))
    
    if tahmin < hedef_sayi:
        print("Daha büyük.")
    elif tahmin > hedef_sayi:
        print("Daha küçük.")
    else:
        print(f"Harika! {hak}. hakkında doğru bildiniz!")
        kazandi = True
        break

if not kazandi:
    print(f"Maalesef hakkınız bitti. Tuttuğum sayı: {hedef_sayi}")
