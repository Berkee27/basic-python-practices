import random

# --- BÖLÜM 1: Dosyaya Rastgele Kesir Yazma ---
try:
    # "kesirler.txt" dosyasını yazma modunda açıyoruz
    f = open("kesirler.txt", "w")
    for i in range(50):
        pay = random.randint(0, 48)
        payda = random.randint(0, 15)
        # Pay ve paydayı aralarına "-" koyarak dosyaya yazıyoruz
        f.write(str(pay) + "-" + str(payda) + "\n")
    f.close()
    print("Kesirler dosyası başarıyla oluşturuldu.\n")
except Exception as e:
    print("Dosya oluşturulurken bir hata oluştu:", e)