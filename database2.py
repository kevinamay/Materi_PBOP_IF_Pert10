import mysql.connector
from mysql.connector import errorcode

# =======================================
# 1. Konfigurasi dan Koneksi Database MySQL
# =======================================

# Ganti detail koneksi Anda di sini
MYSQL_CONFIG = {
    'user': 'root',                  # Ganti 'nama_user_mysql' dengan 'root'
    'password': '',                  # Ganti 'password_mysql' dengan string kosong '' (karena tidak ada password)
    'host': '127.0.0.1',             # Atau 'localhost'
    'database': 'pbop_56'            # Ganti 'toko_db_mysql' dengan 'pbop_56'
}

try:
    # Membuat koneksi
    conn = mysql.connector.connect(**MYSQL_CONFIG)
    cursor = conn.cursor()
    print(" Koneksi MySQL berhasil!")

except mysql.connector.Error as err:
    if err.errno == errorcode.ER_ACCESS_DENIED_ERROR:
        print(" Username atau password MySQL salah!")
    elif err.errno == errorcode.ER_BAD_DB_ERROR:
        print(" Database tidak ditemukan. Pastikan 'toko_db_mysql' sudah dibuat.")
    else:
        print(f" Terjadi kesalahan: {err}")
    # Keluar dari program jika koneksi gagal
    exit()

# =======================================
# 2. Membuat tabel jika belum ada (Sintaks MySQL)
# =======================================
try:
    cursor.execute("""
    CREATE TABLE IF NOT EXISTS produk (
        id INT PRIMARY KEY AUTO_INCREMENT,
        nama VARCHAR(255) NOT NULL,
        harga INT NOT NULL,
        stok INT NOT NULL
    )
    """)
    conn.commit()
    print(" Tabel 'produk' siap.")
except Exception as e:
    print(f" Gagal membuat tabel: {e}")
    conn.close()
    exit()


# =======================================
# 3. Function CREATE (Tambah Data)
# =======================================
def tambah_produk(nama, harga, stok):
    try:
        # Menggunakan placeholder '?' yang didukung oleh mysql.connector
        cursor.execute("""
            INSERT INTO produk (nama, harga, stok)
            VALUES (?, ?, ?)
        """, (nama, harga, stok))
        conn.commit()
        print(" Produk berhasil ditambahkan!")
    except Exception as e:
        print(f" Gagal menambah produk: {e}")


# =======================================
# 4. Function READ (Tampilkan Data)
# =======================================
def tampilkan_produk():
    try:
        cursor.execute("SELECT * FROM produk")
        data = cursor.fetchall()

        if not data:
            print("Tidak ada data produk.")
            return

        print("\nDaftar Produk:")
        print("-" * 40)
        for row in data:
            # row[0] adalah id, row[1] nama, dst.
            print(f"ID: {row[0]}")
            print(f"Nama: {row[1]}")
            print(f"Harga: Rp{row[2]}")
            print(f"Stok: {row[3]}")
            print("-" * 40)
    except Exception as e:
        print(f" Gagal menampilkan produk: {e}")


# =======================================
# 5. Function UPDATE (Edit Data)
# =======================================
def update_produk(id_produk, nama_baru, harga_baru, stok_baru):
    try:
        cursor.execute("""
            UPDATE produk
            SET nama = ?, harga = ?, stok = ?
            WHERE id = ?
        """, (nama_baru, harga_baru, stok_baru, id_produk))
        conn.commit()
        
        # Cek apakah ada baris yang benar-benar diupdate
        if cursor.rowcount > 0:
            print("✔ Produk berhasil diperbarui!")
        else:
            print(f"⚠ Produk dengan ID {id_produk} tidak ditemukan.")
            
    except Exception as e:
        print(f" Gagal memperbarui produk: {e}")


# =======================================
# 6. Function DELETE (Hapus Data)
# =======================================
def hapus_produk(id_produk):
    try:
        cursor.execute("DELETE FROM produk WHERE id = ?", (id_produk,))
        conn.commit()
        
        # Cek apakah ada baris yang benar-benar dihapus
        if cursor.rowcount > 0:
            print("✔ Produk berhasil dihapus!")
        else:
            print(f"⚠ Produk dengan ID {id_produk} tidak ditemukan.")
            
    except Exception as e:
        print(f"❌ Gagal menghapus produk: {e}")


# =======================================
# 7. Menu Utama
# =======================================
def menu():
    while True:
        print("\n=== SISTEM CRUD PRODUK (MySQL) ===")
        print("1. Tambah Produk")
        print("2. Tampilkan Produk")
        print("3. Update Produk")
        print("4. Hapus Produk")
        print("5. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1":
            try:
                nama = input("Nama produk: ")
                harga = int(input("Harga: "))
                stok = int(input("Stok: "))
                tambah_produk(nama, harga, stok)
            except ValueError:
                print("Input Harga atau Stok harus berupa angka.")

        elif pilihan == "2":
            tampilkan_produk()

        elif pilihan == "3":
            try:
                idp = int(input("Masukkan ID produk yang akan diupdate: "))
                nama = input("Nama baru: ")
                harga = int(input("Harga baru: "))
                stok = int(input("Stok baru: "))
                update_produk(idp, nama, harga, stok)
            except ValueError:
                print("Input ID, Harga, atau Stok harus berupa angka.")


        elif pilihan == "4":
            try:
                idp = int(input("Masukkan ID produk yang akan dihapus: "))
                hapus_produk(idp)
            except ValueError:
                print("Input ID harus berupa angka.")

        elif pilihan == "5":
            print("Keluar aplikasi...")
            break

        else:
            print("Pilihan tidak valid!")


# =======================================
# Menjalankan program dan Menutup Koneksi
# =======================================
if __name__ == "__main__":
    menu()
    # Tutup koneksi setelah program selesai
    if 'conn' in locals() and conn.is_connected():
        conn.close()
        print("✔ Koneksi MySQL ditutup.")