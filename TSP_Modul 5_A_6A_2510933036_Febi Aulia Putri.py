class Kontak:
    def __init__(self, kode, nama, no_telp, email):
        self.kode =kode
        self.nama =nama
        self.no_telp =no_telp
        self.email =email

    def tampilkan_kontak(self):
        print(f"{self.kode}: {self.nama} no telp: {self.no_telp} email: {self.email}")
daftar_kontak = [
    Kontak("C01", "ahmad dahlan"  , "081234567890"   , "Ahmad@mail.com"),
    Kontak("C02", "susi susanti"  , "081298765432"   , "Susi@mail.com"),
    Kontak("C03", "dewi kartika"  , "082143658709"   , "Dewi@mail.com"),
    Kontak("C04", "arya putra"    , "082189674523"   , "Arya@mail.com")
]

while True:
    print("\n=== Menu Pengelolaan Program ===")
    print("1. tampilkan daftar kontak")
    print("2. tambah kontak baru")
    print("3. menghapus kontak berdasarkan kode")
    print("4. menampilkan daftar kontak setelah perubahan")
    print("5. mencari kontak berdasarkan nama")
    print("6. keluar")
    pilihan = input("pilih menu (1–6): ")
    print("===============================================")

    if pilihan == "1":
        print("\nDaftar Kontak Awal")
        for KontakAwal in daftar_kontak:
            KontakAwal.tampilkan_kontak()

    elif pilihan == "2":
        def tambah_kontak():
            print("\nTambah Kontak Baru")
        nomor_urut = len(daftar_kontak) + 1
        kode_baru = f"C{nomor_urut:02d}"    
        nama = input("masukkan nama: ")
        no_telp = input("masukkan no.telp: ")
        email = input("masukkan email: ")
        daftar_kontak.append(Kontak(kode_baru, nama, no_telp, email))
        print("kontak berhasil ditambahkan")

    elif pilihan == "3":
        def hapus_kontak():
          print("\nMenghapus Kontak")
        kode = input("masukkan kode kontak yang ingin dihapus: ").upper()
        for i in daftar_kontak:
            if i.kode == kode:
                daftar_kontak.remove(i)
                print("kontak berhasil dihapus.")
            break
        else:
            print("kode kontak tidak ditemukan!")
    
    elif pilihan == "4":
         print("\nMenampilkan Daftar Kontak Setelah Perubahan")
         for kontakTerbaru in daftar_kontak:
             kontakTerbaru.tampilkan_kontak()

    elif pilihan =="5":
        def cari_kontak():
            print("\nMencari Kontak Berdasarkan Nama")
        nama_dicari = input("masukkan nama yang dicari: ")
        for KontakAwal in daftar_kontak:
            if nama_dicari in kontakTerbaru.nama:
                print("\nHasil pencarian:")
                kontakTerbaru.tampilkan_kontak()
            break
        else:
            print("kontak tidak ditemukan")

    elif pilihan == "6":
        print("\nProgram selesai")
        break

    else:
        print("pilihan tidak valid,silakan pilih angka 1–6")
