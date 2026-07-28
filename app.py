import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="Book Scraper",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Book Scraper")
st.write("Data hasil scraping menggunakan Scrapy")

json_path = "scrapy_project/books.json"

if os.path.exists(json_path):

    df = pd.read_json(json_path)

    st.success(f"Jumlah data: {len(df)} buku")

    keyword = st.text_input("Cari Judul Buku")

    if keyword:
        df = df[df["title"].str.contains(keyword, case=False, na=False)]

    # Menampilkan tabel
    st.data_editor(df, width="stretch")

    # Tombol download
    with open(json_path, "rb") as file:
        st.download_button(
            label="📥 Download JSON",
            data=file,
            file_name="books.json",
            mime="application/json"
        )

else:
    st.error("❌ File books.json belum ditemukan.")
    st.info("Silakan jalankan Scrapy terlebih dahulu dengan perintah:")
    st.code("scrapy crawl books -o books.json")