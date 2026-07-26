# To-Do App

Project harian ke-11 dari challenge **100 Days 100 Projects**. Aplikasi to-do list sederhana dengan fitur CRUD dasar (Create, Read, Update, Delete).

## Stack

- **Python 3** + **Flask** — web framework
- **SQLite** (lewat modul `sqlite3` bawaan Python) — database

## Fitur

- Tambah task baru
- Lihat semua task
- Tandai task selesai / belum selesai
- Edit judul task
- Hapus task

## Cara Install

1. Pastikan **Python 3** sudah terinstall (`python --version`).
2. (Opsional tapi disarankan) buat virtual environment supaya dependency tidak bentrok dengan project lain:
   ```
   python -m venv venv
   venv\Scripts\activate
   ```
3. Install dependency:
   ```
   pip install -r requirements.txt
   ```

## Cara Menjalankan

```
python app.py
```

Buka browser ke **http://127.0.0.1:5000**.

Database `todo.db` akan otomatis dibuat di folder project saat pertama kali dijalankan.
