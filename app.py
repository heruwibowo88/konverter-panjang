
import streamlit as st

# Pengaturan halaman
st.set_page_config(
    page_title="Konverter Satuan Panjang",
    page_icon="📏",
    layout="centered"
)

# Judul aplikasi
st.title("📏 Konverter Satuan Panjang")
st.write("Aplikasi konversi satuan panjang sederhana.")

# Daftar satuan dan faktor konversi ke meter
satuan = {
    "Kilometer (km)": 1000,
    "Meter (m)": 1,
    "Centimeter (cm)": 0.01,
    "Milimeter (mm)": 0.001
}

# Input angka
angka = st.number_input(
    "Masukkan nilai:",
    min_value=0.0,
    value=1.0
)

# Pilihan satuan
col1, col2 = st.columns(2)

with col1:
    asal = st.selectbox(
        "Dari satuan:",
        list(satuan.keys())
    )

with col2:
    tujuan = st.selectbox(
        "Ke satuan:",
        list(satuan.keys()),
        index=1
    )

# Proses konversi
hasil = angka * satuan[asal] / satuan[tujuan]

# Menampilkan hasil
st.divider()
st.subheader("Hasil Konversi")

st.success(
    f"{angka:g} {asal} = {hasil:g} {tujuan}"
)

st.caption("Dibuat menggunakan Python dan Streamlit.")
