import mysql.connector
import os

# Konfigurasi koneksi database
def get_db_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",       # Sesuaikan dengan user MySQL kamu
        password="",       # Sesuaikan dengan password MySQL kamu
        database="toko_retail"
    )

def cetak_garis():
    print("+" + "-"*47 + "+")

def tampil_menu():
    print("+" + "-"*31 + "+")
    print("|        MENU TOKO RETAIL       |")
    print("+" + "-"*31 + "+")
    print("| 1. Tampil Semua Data          |")
    print("| 2. Tambah Data                |")
    print("| 3. Cari Data                  |")
    print("| 4. Ubah Data                  |")
    print("| 5. Hapus Data                 |")
    print("| 0. Keluar                     |")
    print("+" + "-"*31 + "+")

def tampil_semua_data():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT kode, nama_barang, harga, stok FROM barang")
    rows = cursor.fetchall()
    
    print("\n+" + "-"*53 + "+")
    print("|              DAFTAR BARANG TOKO RETAIL              |")
    print("+" + "-"*53 + "+")
    print(f"| {'#':<2} | {'Kode':<6} | {'Nama Barang':<18} | {'Harga':<7} | {'Stok':<4} |")
    print("+" + "-"*53 + "+")
    
    for idx, row in enumerate(rows, start=1):
        print(f"| {idx:<2} | {row[0]:<6} | {row[1]:<18} | {row[2]:<7} | {row[3]:<4} |")
        
    print("+" + "-"*53 + "+")
    print(f"Total: {len(rows)} barang\n")
    
    cursor.close()
    conn.close()

def tambah_data():
    print("\n--- TAMBAH DATA BARANG ---")
    kode = input("Masukkan Kode Barang: ")
    nama = input("Masukkan Nama Barang: ")
    harga = int(input("Masukkan Harga: "))
    stok = int(input("Masukkan Stok: "))
    
    conn = get_db_connection()
    cursor = conn.cursor()
    try:
        cursor.execute("INSERT INTO barang (kode, nama_barang, harga, stok) VALUES (%s, %s, %s, %s)", (kode, nama, harga, stok))
        conn.commit()
        print("Data berhasil ditambahkan!")
    except mysql.connector.Error as err:
        print(f"Gagal menambahkan data: {err}")
    finally:
        cursor.close()
        conn.close()

def cari_data():
    print("\n--- CARI DATA BARANG ---")
    keyword = input("Masukkan nama atau kode barang yang dicari: ")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    query = "SELECT kode, nama_barang, harga, stok FROM barang WHERE nama_barang LIKE %s OR kode LIKE %s"
    cursor.execute(query, (f"%{keyword}%", f"%{keyword}%"))
    rows = cursor.fetchall()
    
    if rows:
        print("\nHasil Pencarian:")
        for idx, row in enumerate(rows, start=1):
            print(f"{idx}. [{row[0]}] {row[1]} - Harga: {row[2]}, Stok: {row[3]}")
    else:
        print("Data tidak ditemukan.")
    
    cursor.close()
    conn.close()

def ubah_data():
    print("\n--- UBAH DATA BARANG ---")
    kode = input("Masukkan Kode Barang yang ingin diubah: ")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM barang WHERE kode = %s", (kode,))
    if cursor.fetchone():
        nama = input("Masukkan Nama Barang Baru: ")
        harga = int(input("Masukkan Harga Baru: "))
        stok = int(input("Masukkan Stok Baru: "))
        
        cursor.execute("UPDATE barang SET nama_barang = %s, harga = %s, stok = %s WHERE kode = %s", (nama, harga, stok, kode))
        conn.commit()
        print("Data berhasil diubah!")
    else:
        print("Kode barang tidak ditemukan.")
    
    cursor.close()
    conn.close()

def hapus_data():
    print("\n--- HAPUS DATA BARANG ---")
    kode = input("Masukkan Kode Barang yang ingin dihapus: ")
    
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM barang WHERE kode = %s", (kode,))
    if cursor.fetchone():
        cursor.execute("DELETE FROM barang WHERE kode = %s", (kode,))
        conn.commit()
        print("Data berhasil dihapus!")
    else:
        print("Kode barang tidak ditemukan.")
    
    cursor.close()
    conn.close()

def main():
    while True:
        tampil_menu()
        pilihan = input("Pilihan : ")
        
        if pilihan == '1':
            tampil_semua_data()
        elif pilihan == '2':
            tambah_data()
        elif pilihan == '3':
            cari_data()
        elif pilihan == '4':
            ubah_data()
        elif pilihan == '5':
            hapus_data()
        elif pilihan == '0':
            print("Terima kasih telah menggunakan aplikasi ini.")
            break
        else:
            print("Pilihan tidak valid, silakan coba lagi.\n")

if __name__ == "__main__":
    main()