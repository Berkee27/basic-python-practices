

# --- BÖLÜM 2: Dosyadan Okuma ve Listelere Aktarma ---
paylar = []
paydalar = []

try:
    # Dosyayı okuma modunda açıyoruz
    f = open("kesirler.txt", "r")
    for satir in f:
        # Satırdaki boşlukları temizleyip "-" işaretine göre ayırıyoruz
        parcalar = satir.strip().split("-")

        try:
            # Parçaları tam sayıya (int) çevirip listelere ekliyoruz
            paylar.append(int(parcalar[0]))
            paydalar.append(int(parcalar[1]))
        except IndexError:
            print("Hata: Satırda beklenen format bulunamadı (Index Error).")
        except ValueError:
            print("Hata: Sayıya çevrilemeyen karakter bulundu (Value Error).")

    f.close()
except FileNotFoundError:
    print("Hata: Okunacak dosya bulunamadı!")

# --- BÖLÜM 3: Bölme İşlemi ve Hata Ayıklama (Try-Except) ---
print("--- Bölme Sonuçları ---")
for i in range(len(paylar)):
    try:
        # Gerçek bölme işlemini burada deniyoruz
        sonuc = paylar[i] / paydalar[i]
        print(f"{paylar[i]} / {paydalar[i]} = {sonuc:.2f}")
    except ZeroDivisionError:
        # Eğer payda 0 ise programın çökmesini engelleyip bu mesajı yazıyoruz
        print(f"{paylar[i]} / {paydalar[i]} = Mümkün Değil (Sıfıra Bölünme)")