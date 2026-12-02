# Tugas Pertemuan 7 

## Identitas
- **Nama:** Suci Marwah Anissa
- **NIM:** 124140161

## Deskripsi Relasi 2 Model
Aplikasi backend ini menggunakan 2 model berelasi:
1. **Category**: Model untuk kategori produk.
2. **Product**: Model untuk produk, dengan relasi *One-to-Many* ke Category (Foreign Key: `category_id`).

## Langkah Instalasi & Konfigurasi `.env`
1. Clone repo ini.
2. Buat virtual environment: `python -m venv venv`
3. Aktifkan venv: `venv\Scripts\activate` (Windows) / `source venv/bin/activate` (Mac/Linux).
4. Install dependensi: `pip install -e ".[testing]"` dan `pip install "sqlalchemy>=2.0.31" "psycopg2-binary>=2.9.10" python-dotenv "marshmallow>=3.19.0,<4.0.0"`.
5. Salin file `.env.example` ke `.env` (atau buat baru) dan sesuaikan kredensial PostgreSQL lokal Anda.

## Perintah Migrasi Alembic
```bash
alembic -c development.ini upgrade head
Cara Menjalankan Server
bash
pserve development.ini
Cara Menjalankan Pytest
bash
pytest
text

### 🛡️ LANGKAH 2: Cek `.gitignore`
Pastikan di dalam folder `toko_api` ada file `.gitignore` dan isinya ada ini (biar folder `venv` dan file rahasia `.env` nggak ke-upload):
```text
venv/
env/
.env
__pycache__/
*.pyc
.pytest_cache/
testing.sqlite