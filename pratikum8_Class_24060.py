class Usia :
    def __init__(self, Nama, Tahun_Lahir, Usia_Sekarang, Tempat_Lahir):
        self.nama = Nama
        self.Tahun_Lahir = Tahun_Lahir
        self.Usia_Sekarang = Usia_Sekarang
        self.Tempat_Lahir = Tempat_Lahir
        


    def Hitung_Usia(self):
        print(f"Hai! Nama saya {self.nama}, Tahun Lahir Saya {self.Tahun_Lahir},Dan Sekarang Usia Saya {self.Usia_Sekarang}, Tempat Lahir Saya {self.Tempat_Lahir}")

m1 = Usia("Rendi", "2004", "21", "Desa Kubung Kec.Bacan Selatan")
m2 = Usia("Jamia Qomariah", "2003", "22","Desa Kubung Kec.Bacan Selatan" )

m1.Hitung_Usia()
m2.Hitung_Usia()


print("Usia Sekarang Rendi:", m1.Usia_Sekarang)
