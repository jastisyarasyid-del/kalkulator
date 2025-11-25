import streamlit as st

# Judul Aplikasi
st.title("🧮 Kalkulator Sederhana")

# Input Angka
angka1 = st.number_input("Masukkan angka pertama:", value=0.0)
angka2 = st.number_input("Masukkan angka kedua:", value=0.0)

# Pilih Operasi
operasi = st.selectbox(
    "Pilih operasi:",
    ("Tambah (+)", "Kurang (-)", "Kali (×)", "Bagi (÷)")
)

# Tombol Hitung
if st.button("Hitung"):
    if operasi == "Tambah (+)":
        hasil = angka1 + angka2
    elif operasi == "Kurang (-)":
        hasil = angka1 - angka2
    elif operasi == "Kali (×)":
        hasil = angka1 * angka2
    elif operasi == "Bagi (÷)":
        if angka2 == 0:
            hasil = "Error: Pembagian dengan nol!"
        else:
            hasil = angka1 / angka2

    st.success(f"Hasil: {hasil}")
