import random
import string

normal_sifre = string.digits + string.ascii_letters + string.punctuation
sayisal_sifre = string.digits

print("=== Smart Password Generator ===")
print("Hosgeldiniz :3")

while True:
	print("1 - Normal Şifre")
	print("2 - Sadece Sayısal Şifre")
	print("3 - Çıkış")
	
	secim = int(input("Hangisini Yapmak İstiyorsunuz ?"))
	if secim == 1:
		sifre = ""
		karakter_Sayisi = int(input("Kaç Karakterli Bir Şifre İstiyorsunuz ? "))
		for i in range(karakter_Sayisi):
			sifre = sifre + random.choice(normal_sifre)
		print(f"Şifreniz: {sifre}")

	elif secim == 2:
		sifre = ""
		karakter_Sayisi = int(input("Kaç Karakterli Bir Şifre İstiyorsunuz ? "))
		for i in range(karakter_Sayisi):
			sifre = sifre + random.choice(sayisal_sifre)
		print(f"Şifreniz: {sifre}")
	
	else:
		print("Tekrar Görüsmek Üzeree c:")
		break