# UAS Information Retrieval

## Nama
Muhammad Akbar

## NIM
23146078

## Mata Kuliah
Information Retrieval (SIF502)

## Deskripsi
Project ini dibuat untuk memenuhi tugas Ujian Akhir Semester (UAS) mata kuliah Information Retrieval. Aplikasi menggunakan Scrapy untuk mengambil data buku dari website https://books.toscrape.com kemudian menampilkan hasilnya menggunakan Streamlit.

## Cara Menjalankan

### Install Library

```bash
pip install -r requirements.txt
```

### Menjalankan Scrapy

```bash
scrapy crawl books -o books.json
```

### Menjalankan Streamlit

```bash
streamlit run app.py
```