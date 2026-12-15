"""Mengelola penyimpanan laporan KotaKita dalam file JSON."""

import json
from pathlib import Path


DATA_FILE = Path(__file__).with_name("data.json")


def load_reports():
    """Membaca semua laporan. Buat file kosong jika data.json belum tersedia."""
    if not DATA_FILE.exists():
        save_reports([])
        return []

    try:
        with DATA_FILE.open("r", encoding="utf-8") as file:
            reports = json.load(file)
    except json.JSONDecodeError as error:
        raise ValueError(
            "Isi data.json tidak valid. Periksa atau perbaiki file tersebut "
            "sebelum menjalankan aplikasi kembali."
        ) from error

    if not isinstance(reports, list):
        raise ValueError("Format data.json tidak valid: data utama harus berupa daftar.")

    required_fields = {"id", "judul", "lokasi", "kategori", "keterangan", "status", "tanggal"}
    text_fields = required_fields - {"id", "status"}
    for number, report in enumerate(reports, start=1):
        if not isinstance(report, dict) or not required_fields.issubset(report):
            raise ValueError(
                f"Format laporan ke-{number} tidak valid. "
                "Pastikan semua kolom laporan tersedia."
            )
        if (
            not isinstance(report["id"], int)
            or isinstance(report["id"], bool)
            or report["id"] < 1
            or any(not isinstance(report[field], str) for field in text_fields)
            or report["status"] not in ("Menunggu", "Diproses", "Selesai")
        ):
            raise ValueError(f"Isi laporan ke-{number} tidak valid.")

    return reports


def save_reports(reports):
    """Menyimpan daftar laporan ke file JSON dengan format yang mudah dibaca."""
    with DATA_FILE.open("w", encoding="utf-8") as file:
        json.dump(reports, file, ensure_ascii=False, indent=4)
