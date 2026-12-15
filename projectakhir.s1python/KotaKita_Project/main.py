"""Program utama KotaKita – Sistem Pelaporan Masalah Lingkungan Kota."""

import logika


def show_menu():
    """Menampilkan pilihan menu utama."""
    print(
        "\n===== KOTAKITA =====\n"
        "1. Tambah laporan\n"
        "2. Lihat semua laporan\n"
        "3. Ubah laporan\n"
        "4. Hapus laporan\n"
        "5. Ubah status laporan\n"
        "6. Lihat statistik\n"
        "0. Keluar"
    )


def main():
    """Menjalankan menu sampai pengguna memilih keluar."""
    actions = {
        "1": logika.add_report,
        "2": logika.show_reports,
        "3": logika.update_report,
        "4": logika.delete_report,
        "5": logika.update_status,
        "6": logika.show_statistics,
    }

    while True:
        show_menu()
        choice = input("Pilih menu: ").strip()
        if choice == "0":
            print("Terima kasih telah menggunakan KotaKita.")
            break
        if choice not in actions:
            print("Pilihan tidak valid. Silakan pilih menu yang tersedia.")
            continue
        try:
            actions[choice]()
        except (OSError, ValueError) as error:
            print(f"Gagal memproses data: {error}")


if __name__ == "__main__":
    main()
