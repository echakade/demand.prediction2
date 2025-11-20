import streamlit as st
import pandas as pd
import pickle

# Load model
with open("rf_pipeline.sav", "rb") as file:
    model = pickle.load(file)

st.title("Prediksi Jumlah Permintaan Produk")

# Daftar opsi kategori untuk selectbox
kategori_options = ["", "Others", "Popok Bayi", "Popok Dewasa", "Susu Bayi", "Tisu Basah"]
libur_options = ["", "Ya", "Tidak"]
event_options = ["", "Ya", "Tidak"]

st.subheader("Masukkan Data untuk Prediksi")

# --------------------------
# 2 Kolom Input
# --------------------------
col1, col2 = st.columns(2)

with col1:
    'SKU': st.text_input("SKU", value=""),
    'Kategori': st.selectbox("Kategori", kategori_options, index=0),
    'Harga Awal': st.number_input("Harga Awal", value=0),
    'Potongan Harga': st.number_input("Potongan Harga", value=0),
    'Voucher Penjual': st.number_input("Voucher Penjual", value=0),

with col2:
    'Voucher Shopee': st.number_input("Voucher Shopee", value=0),
    'Potongan Koin Shopee': st.number_input("Potongan Koin Shopee", value=0),
    'Diskon Ongkos Kirim': st.number_input("Diskon Ongkos Kirim", value=0),
    'Libur Nasional': st.selectbox("Libur Nasional", libur_options, index=0),
    'Even Shopee': st.selectbox("Even Shopee", event_options, index=0)

# --------------------------
# Data dikumpulkan untuk prediksi
# --------------------------
input_data = {
    'SKU': SKU,
    'Kategori': Kategori,
    'Harga Awal': Harga,
    'Potongan Harga': Potongan Harga,
    'Voucher Penjual': Voucher Penjual,
    'Voucher Shopee': Voucher Shopee,
    'Potongan Koin Shopee': EventPotongan Koin Shopee,
    'Diskon Ongkos Kirim': Diskon Ongkos Kirim,
    'Libur Nasional': Libur Nasional,
    'Even Shopee': Even Shopee
}

# --------------------------
# Tombol Prediksi
# --------------------------
if st.button("Prediksi"):
    # Validasi input agar tidak kosong
    if (
        input_data['SKU'] == "" or
        input_data['Kategori'] == "" or
        input_data['Libur Nasional'] == "" or
        input_data['Even Shopee'] == ""
    ):
        st.warning("Mohon lengkapi semua kolom sebelum melakukan prediksi.")
    else:
        df_input = pd.DataFrame([input_data])
        prediksi = model.predict(df_input)
        st.success(f"Prediksi Jumlah Terjual: {int(prediksi[0])}")
