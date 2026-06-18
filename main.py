import csv
import os

FILE_CSV = "postingan.csv"

# Stack untuk Undo Delete
stack_hapus = []

# Membuat file CSV jika belum ada
if not os.path.exists(FILE_CSV):
    with open(FILE_CSV, mode="w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["id", "username", "isi_postingan"])


# Membaca data dari CSV ke Dictionary
def baca_data():
    data = {}

    with open(FILE_CSV, mode="r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            data[int(row["id"])] = {
                "username": row["username"],
                "isi_postingan": row["isi_postingan"]
            }

    return data


# Menyimpan Dictionary ke CSV
def simpan_data(data):
    with open(FILE_CSV, mode="w", newline="") as file:
        writer = csv.writer(file)

        writer.writerow(["id", "username", "isi_postingan"])

        for id_post, isi in data.items():
            writer.writerow([
                id_post,
                isi["username"],
                isi["isi_postingan"]
            ])


# CREATE
def tambah_postingan():
    data = baca_data()

    if len(data) == 0:
        id_baru = 1
    else:
        id_baru = max(data.keys()) + 1

    username = input("Username : ")
    postingan = input("Isi Postingan : ")

    data[id_baru] = {
        "username": username,
        "isi_postingan": postingan
    }

    simpan_data(data)

    print("\nPostingan berhasil ditambahkan!")


# READ
def lihat_postingan():
    data = baca_data()

    if not data:
        print("\nBelum ada postingan.")
        return

    print("\n===== DAFTAR POSTINGAN =====")
    print("-" * 60)

    for id_post, isi in data.items():
        print(
            f"ID: {id_post} | "
            f"User: {isi['username']} | "
            f"Post: {isi['isi_postingan']}"
        )


# UPDATE
def edit_postingan():
    data = baca_data()

    id_post = int(input("Masukkan ID Postingan : "))

    if id_post in data:
        isi_baru = input("Isi Postingan Baru : ")

        data[id_post]["isi_postingan"] = isi_baru

        simpan_data(data)

        print("Postingan berhasil diperbarui!")
    else:
        print("ID tidak ditemukan.")


# DELETE
def hapus_postingan():
    data = baca_data()

    id_post = int(input("Masukkan ID Postingan : "))

    if id_post in data:

        # Simpan ke Stack
        stack_hapus.append(
            (
                id_post,
                data[id_post]
            )
        )

        del data[id_post]

        simpan_data(data)

        print("Postingan berhasil dihapus.")
    else:
        print("ID tidak ditemukan.")


# SEARCHING (Linear Search)
def cari_postingan():
    data = baca_data()

    kata_kunci = input("Masukkan kata kunci : ").lower()

    ditemukan = False

    print("\n===== HASIL PENCARIAN =====")

    for id_post, isi in data.items():

        if (kata_kunci in isi["username"].lower()
                or kata_kunci in isi["isi_postingan"].lower()):

            print(
                f"ID: {id_post} | "
                f"User: {isi['username']} | "
                f"Post: {isi['isi_postingan']}"
            )

            ditemukan = True

    if not ditemukan:
        print("Data tidak ditemukan.")


# SORTING (Bubble Sort)
def urutkan_postingan():
    data = baca_data()

    daftar = []

    for id_post, isi in data.items():
        daftar.append([
            id_post,
            isi["username"],
            isi["isi_postingan"]
        ])

    n = len(daftar)

    for i in range(n):
        for j in range(0, n - i - 1):

            if daftar[j][1].lower() > daftar[j + 1][1].lower():
                daftar[j], daftar[j + 1] = daftar[j + 1], daftar[j]

    print("\n===== DATA TERURUT =====")

    for item in daftar:
        print(
            f"ID: {item[0]} | "
            f"User: {item[1]} | "
            f"Post: {item[2]}"
        )


# UNDO DELETE (Stack)
def undo_hapus():
    if len(stack_hapus) == 0:
        print("Tidak ada data yang bisa dikembalikan.")
        return

    data = baca_data()

    id_post, isi = stack_hapus.pop()

    data[id_post] = isi

    simpan_data(data)

    print("Postingan berhasil dikembalikan!")


# MENU
while True:

    print("\n")
    print("=" * 40)
    print("       MINI SOCIAL MEDIA")
    print("=" * 40)
    print("1. Tambah Postingan")
    print("2. Lihat Postingan")
    print("3. Edit Postingan")
    print("4. Hapus Postingan")
    print("5. Cari Postingan")
    print("6. Urutkan Postingan")
    print("7. Undo Hapus")
    print("8. Keluar")

    pilihan = input("Pilih menu : ")

    if pilihan == "1":
        tambah_postingan()

    elif pilihan == "2":
        lihat_postingan()

    elif pilihan == "3":
        edit_postingan()

    elif pilihan == "4":
        hapus_postingan()

    elif pilihan == "5":
        cari_postingan()

    elif pilihan == "6":
        urutkan_postingan()

    elif pilihan == "7":
        undo_hapus()

    elif pilihan == "8":
        print("Program selesai.")
        break

    else:
        print("Menu tidak tersedia.")