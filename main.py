import tkinter as tk
from tkinter import messagebox


def roma_sayiya_cevir(roma):
    """Roma rakamını sayıya çevirir"""
    # Roma harfleri ve değerleri
    degerler = {
        'I': 1, 'V': 5, 'X': 10, 'L': 50,
        'C': 100, 'D': 500, 'M': 1000
    }

    # Boş mu kontrol et
    if not roma:
        return None, "Lütfen bir Roma rakamı girin!"

    roma = roma.upper().strip()

    # Hatalı harf var mı kontrol et
    for harf in roma:
        if harf not in degerler:
            return None, f"Geçersiz harf: '{harf}'"

    # Çevirme işlemi
    toplam = 0
    onceki = 0

    # Tersten oku
    for harf in reversed(roma):
        deger = degerler[harf]
        if deger < onceki:
            toplam -= deger
        else:
            toplam += deger
        onceki = deger

    # 1-4999 arasında mı?
    if toplam < 1 or toplam > 4999:
        return None, "Sayı 1-4999 arasında olmalıdır!"

    # Doğru yazılmış mı kontrol et
    if sayi_romaya_cevir(toplam) != roma:
        return None, "Hatalı Roma rakamı formatı!"

    return toplam, None


def sayi_romaya_cevir(sayi):
    """Sayıyı Roma rakamına çevirir"""
    sayilar = [1000, 900, 500, 400, 100, 90, 50, 40, 10, 9, 5, 4, 1]
    romalar = ['M', 'CM', 'D', 'CD', 'C', 'XC', 'L', 'XL', 'X', 'IX', 'V', 'IV', 'I']

    sonuc = ''
    for i in range(len(sayilar)):
        adet = sayi // sayilar[i]
        sonuc += romalar[i] * adet
        sayi -= sayilar[i] * adet
    return sonuc


def cevir():
    """Çevir butonuna basılınca çalışır"""
    roma_degeri = giris_kutusu.get()

    sonuc, hata = roma_sayiya_cevir(roma_degeri)

    if hata:
        sonuc_yazisi.config(text="")
        messagebox.showerror("Hata", hata)
    else:
        sonuc_yazisi.config(
            text=f"{roma_degeri.upper()} = {sonuc}",
            fg="#27ae60",
            font=("Arial", 24, "bold")
        )


def temizle():
    """Temizle butonuna basılınca çalışır"""
    giris_kutusu.delete(0, tk.END)
    sonuc_yazisi.config(text="")
    giris_kutusu.focus()


def enter_basildi(event):
    """Enter tuşuna basılınca çalışır"""
    cevir()


# Pencere oluştur
pencere = tk.Tk()
pencere.title("Roma Rakamı Çevirici")
pencere.geometry("550x550")
pencere.resizable(False, False)
pencere.configure(bg="#ecf0f1")

# Başlık
baslik = tk.Label(
    pencere,
    text="🏛️ Roma Rakamı Çevirici",
    font=("Arial", 22, "bold"),
    bg="#ecf0f1",
    fg="#2c3e50"
)
baslik.pack(pady=20)

# Alt başlık
alt_baslik = tk.Label(
    pencere,
    text="1-4999 arası Roma rakamlarını sayıya çevirin",
    font=("Arial", 11),
    bg="#ecf0f1",
    fg="#7f8c8d"
)
alt_baslik.pack()

# Giriş alanı
giris_alani = tk.Frame(pencere, bg="#ecf0f1")
giris_alani.pack(pady=25)

giris_etiketi = tk.Label(
    giris_alani,
    text="Roma Rakamı:",
    font=("Arial", 12, "bold"),
    bg="#ecf0f1",
    fg="#2c3e50"
)
giris_etiketi.pack(anchor="w")

giris_kutusu = tk.Entry(
    giris_alani,
    font=("Arial", 16),
    width=25,
    justify="center",
    bd=2,
    relief="solid"
)
giris_kutusu.pack(pady=10, ipady=8)
giris_kutusu.focus()
giris_kutusu.bind("<Return>", enter_basildi)

# Butonlar
buton_alani = tk.Frame(pencere, bg="#ecf0f1")
buton_alani.pack(pady=10)

cevir_butonu = tk.Button(
    buton_alani,
    text="Çevir",
    font=("Arial", 12, "bold"),
    bg="#3498db",
    fg="white",
    width=12,
    height=2,
    cursor="hand2",
    bd=0,
    command=cevir
)
cevir_butonu.pack(side="left", padx=5)

temizle_butonu = tk.Button(
    buton_alani,
    text="Temizle",
    font=("Arial", 12, "bold"),
    bg="#95a5a6",
    fg="white",
    width=12,
    height=2,
    cursor="hand2",
    bd=0,
    command=temizle
)
temizle_butonu.pack(side="left", padx=5)

# Sonuç
sonuc_yazisi = tk.Label(
    pencere,
    text="",
    font=("Arial", 20, "bold"),
    bg="#ecf0f1",
    fg="#27ae60",
    height=2
)
sonuc_yazisi.pack(pady=15)

# Örnekler
ornekler_alani = tk.Frame(pencere, bg="#ffffff", bd=2, relief="groove")
ornekler_alani.pack(pady=15, padx=30, fill="x")

ornekler_baslik = tk.Label(
    ornekler_alani,
    text="📚 Örnek Kullanımlar:",
    font=("Arial", 11, "bold"),
    bg="#ffffff",
    fg="#2c3e50"
)
ornekler_baslik.pack(pady=(10, 5))

ornek1 = tk.Label(
    ornekler_alani,
    text="IV = 4     |     IX = 9     |     XL = 40     |     XC = 90",
    font=("Arial", 10),
    bg="#ffffff",
    fg="#34495e"
)
ornek1.pack(pady=2)

ornek2 = tk.Label(
    ornekler_alani,
    text="CD = 400     |     CM = 900     |     MCMXC = 1990",
    font=("Arial", 10),
    bg="#ffffff",
    fg="#34495e"
)
ornek2.pack(pady=2)

ornek3 = tk.Label(
    ornekler_alani,
    text="MMXXIV = 2024     |     MMMCMXCIX = 3999",
    font=("Arial", 10),
    bg="#ffffff",
    fg="#34495e"
)
ornek3.pack(pady=(2, 10))

# Pencereyi başlat
pencere.mainloop()