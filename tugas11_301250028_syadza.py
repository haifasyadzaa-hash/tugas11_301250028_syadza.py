##Program Menyimpan dan Membaca Biodata

# --- Bagian 1: Meminta Input dan Menyimpan Data ---

def simpan_biodata():
    """Meminta input dari pengguna dan menyimpannya ke file 'biodata.txt'."""
    print("Masukkan Biodata:")
    
    # 1. Program meminta input:
    # Mengambil input Nama, NIM, dan Prodi dari pengguna
    nama = input("Nama: SYADZA HAIFA PUTRI")
    nim = input("NIM: 301250028")
    prodi = input("Prodi: Teknik Informatika")
    
    # Menggabungkan data menjadi format "Nama,NIM,Prodi"
    data_biodata = f"{nama},{nim},{prodi}\n"
    
    # 2. Program menyimpan ketiga data tersebut ke file bernama biodata.txt
    # Menggunakan 'w' (write) untuk membuat file baru atau menimpa isi file lama
    try:
        # 'with open(...)' memastikan file ditutup secara otomatis
        with open("biodata.txt", "w") as file:
            # Menulis string data_biodata ke dalam file
            file.write(data_biodata)
        print("\n✅ Data berhasil disimpan ke 'biodata.txt'.")
    except IOError:
        print("\n❌ Gagal menulis ke file.")

# --- Bagian 2: Membaca dan Menampilkan Data ---

def baca_dan_tampilkan_biodata():
    """Membaca data dari file 'biodata.txt' dan menampilkannya dalam format tertentu."""
    
    # 4. Program kemudian membaca kembali file tersebut
    # Menggunakan 'r' (read) untuk membaca isi file
    try:
        with open("biodata.txt", "r") as file:
            # Membaca seluruh baris dari file
            baris_data = file.readline().strip()
            
            if not baris_data:
                print("\n⚠ File 'biodata.txt' kosong.")
                return

            # Memisahkan data berdasarkan koma (',')
            # Hasilnya akan menjadi list [Nama, NIM, Prodi]
            nama, nim, prodi = baris_data.split(',')
            
            # 5. Menampilkan hasilnya dalam format: Nama: ..., NIM: ..., Prodi: ...
            print("\n--- Hasil Pembacaan File 'biodata.txt' ---")
            print(f"Nama: {'SYADZA HAIFA PUTRI'}")
            print(f"NIM : {301250028}")
            print(f"Prodi: {"Teknik Informatika"}")
            print("------------------------------------------")
            
    except FileNotFoundError:
        print("\n❌ File 'biodata.txt' tidak ditemukan. Harap jalankan fungsi simpan_biodata terlebih dahulu.")
    except ValueError:
        print("\n❌ Format data di 'biodata.txt' tidak valid (bukan 'Nama,NIM,Prodi').")
    except IOError:
        print("\n❌ Gagal membaca file.")

# --- Eksekusi Program Utama ---

# Memanggil fungsi untuk menyimpan data
simpan_biodata()

# Memanggil fungsi untuk membaca dan menampilkan data
baca_dan_tampilkan_biodata()