"""Fungsi-fungsi untuk mengelola laporan masalah lingkungan kota."""

from datetime import datetime

from db_manager import load_reports, save_reports


STATUSES = ("Menunggu", "Diproses", "Selesai")
DEFAULT_CATEGORIES = (
    "Jalan rusak",
    "Lampu jalan",
    "Saluran air tersumbat",
    "Sampah menumpuk",
    "Fasilitas umum rusak",
    "Lainnya",
)


def _read_required(prompt):
    """Meminta teks yang tidak boleh kosong."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("Input tidak boleh kosong.")


def _choose_category(current=None):
    """Meminta kategori laporan dari pilihan yang tersedia."""
    print("Pilih kategori:")
    for number, category in enumerate(DEFAULT_CATEGORIES, start=1):
        print(f"{number}. {category}")
    if current:
        print(f"Tekan Enter untuk mempertahankan: {current}")

    while True:
        choice = input("Nomor kategori: ").strip()
        if not choice and current:
            return current
        if choice.isdigit() and 1 <= int(choice) <= len(DEFAULT_CATEGORIES):
            return DEFAULT_CATEGORIES[int(choice) - 1]
        print("Pilihan kategori tidak valid. Silakan coba lagi.")


def _choose_status(current=None):
    """Meminta status laporan dari pilihan yang tersedia."""
    print("Pilih status:")
    for number, status in enumerate(STATUSES, start=1):
        print(f"{number}. {status}")
    if current:
        print(f"Tekan Enter untuk mempertahankan: {current}")

    while True:
        choice = input("Nomor status: ").strip()
        if not choice and current:
            return current
        if choice.isdigit() and 1 <= int(choice) <= len(STATUSES):
            return STATUSES[int(choice) - 1]
        print("Pilihan status tidak valid. Silakan coba lagi.")


def _find_report(reports, report_id):
    """Mencari laporan berdasarkan ID atau mengembalikan None."""
    for report in reports:
        if report["id"] == report_id:
            return report
    return None


def _read_report_id(prompt):
    """Meminta ID laporan berupa bilangan bulat positif."""
    try:
        report_id = int(input(prompt).strip())
    except ValueError:
        print("ID harus berupa angka.")
        return None

    if report_id <= 0:
        print("ID harus berupa angka positif.")
        return None
    return report_id


def show_reports():
    """Menampilkan seluruh laporan yang tersimpan."""
    reports = load_reports()
    if not reports:
        print("Belum ada laporan.")
        return reports

    print("\n=== DAFTAR LAPORAN ===")
    for report in reports:
        print(
            f"\nID: {report['id']} | {report['judul']}\n"
            f"Lokasi: {report['lokasi']}\n"
            f"Kategori: {report['kategori']} | Status: {report['status']}\n"
            f"Keterangan: {report['keterangan']}\n"
            f"Tanggal: {report['tanggal']}"
        )
    return reports


def add_report():
    """Membuat laporan baru, menyimpannya ke JSON, lalu mengembalikannya."""
    reports = load_reports()
    report_id = max((report["id"] for report in reports), default=0) + 1
    report = {
        "id": report_id,
        "judul": _read_required("Judul laporan: "),
        "lokasi": _read_required("Lokasi: "),
        "kategori": _choose_category(),
        "keterangan": _read_required("Keterangan: "),
        "status": "Menunggu",
        "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    }
    reports.append(report)
    save_reports(reports)
    print(f"Laporan berhasil ditambahkan dengan ID {report_id}.")
    return report


def update_report():
    """Mengubah detail laporan dan mengembalikan laporan yang diperbarui."""
    reports = load_reports()
    report_id = _read_report_id("Masukkan ID laporan yang akan diubah: ")
    if report_id is None:
        return None

    report = _find_report(reports, report_id)
    if report is None:
        print("Laporan dengan ID tersebut tidak ditemukan.")
        return None

    print("Tekan Enter jika ingin mempertahankan nilai saat ini.")
    for field, label in (("judul", "Judul"), ("lokasi", "Lokasi"), ("keterangan", "Keterangan")):
        value = input(f"{label} [{report[field]}]: ").strip()
        if value:
            report[field] = value
    report["kategori"] = _choose_category(report["kategori"])
    report["status"] = _choose_status(report["status"])
    save_reports(reports)
    print("Laporan berhasil diperbarui.")
    return report


def delete_report():
    """Menghapus laporan berdasarkan ID dan mengembalikan data yang dihapus."""
    reports = load_reports()
    report_id = _read_report_id("Masukkan ID laporan yang akan dihapus: ")
    if report_id is None:
        return None

    report = _find_report(reports, report_id)
    if report is None:
        print("Laporan dengan ID tersebut tidak ditemukan.")
        return None

    confirmation = input(f"Hapus laporan '{report['judul']}'? (y/n): ").strip().lower()
    if confirmation != "y":
        print("Penghapusan dibatalkan.")
        return None

    reports.remove(report)
    save_reports(reports)
    print("Laporan berhasil dihapus.")
    return report


def update_status():
    """Mengubah status dan mengembalikan laporan yang diperbarui."""
    reports = load_reports()
    report_id = _read_report_id("Masukkan ID laporan: ")
    if report_id is None:
        return None

    report = _find_report(reports, report_id)
    if report is None:
        print("Laporan dengan ID tersebut tidak ditemukan.")
        return None

    report["status"] = _choose_status(report["status"])
    save_reports(reports)
    print("Status laporan berhasil diperbarui.")
    return report


def show_statistics():
    """Menampilkan dan mengembalikan rekap laporan per kategori dan status."""
    reports = load_reports()
    category_counts = {}
    status_counts = {status: 0 for status in STATUSES}
    for report in reports:
        category = report["kategori"]
        category_counts[category] = category_counts.get(category, 0) + 1
        status_counts[report["status"]] += 1

    print("\n=== STATISTIK LAPORAN ===")
    print(f"Total laporan: {len(reports)}")
    print("Berdasarkan kategori:")
    if category_counts:
        for category, count in sorted(category_counts.items()):
            print(f"- {category}: {count}")
    else:
        print("- Belum ada laporan.")

    print("Berdasarkan status:")
    for status in STATUSES:
        print(f"- {status}: {status_counts[status]}")

    return {
        "total": len(reports),
        "kategori": category_counts,
        "status": status_counts,
    }
