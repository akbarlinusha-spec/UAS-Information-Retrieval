# UAS Information Retrieval

## Nama
Muhammad Akbar

## NIM
ISI NIM ANDA

## Mata Kuliah
Information Retrieval

## Deskripsi
Aplikasi ini menggunakan Scrapy untuk mengambil data buku dari https://books.toscrape.com dan menampilkannya menggunakan Streamlit.

## Cara Menjalankan

Install library

```bash
pip install -r requirements.txt
```

Menjalankan Scrapy

```bash
scrapy crawl books -o books.json
```

Menjalankan Streamlit

```bash
streamlit run app.py
```