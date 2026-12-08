import streamlit as st

# Hitung total item di keranjang dari session_state
total_item = 0
for item in st.session_state.keranjang:
    total_item = total_item + item["jumlah"]

# Banner pembuka menggunakan komponen bawaan Streamlit
with st.container(border=True):
    st.title("Selamat Datang di Kafe Sederhana")
    st.write("Pesan makanan dan minuman favorit Anda dengan cepat, rapi, dan tanpa antre.")

# Ringkasan singkat kondisi aplikasi saat ini
col1, col2, col3 = st.columns(3)
with col1:
    with st.container(border=True):
        st.metric("Menu Tersedia", "6 item")
with col2:
    with st.container(border=True):
        st.metric("Di Keranjang", f"{total_item} item")
with col3:
    with st.container(border=True):
        st.metric("Total Pesanan", f"{len(st.session_state.riwayat)} transaksi")

st.subheader("Cara Pemesanan")
with st.container(border=True):
    st.markdown(
        """
        1. Buka halaman **Daftar Menu**, pilih kategori jika perlu, tentukan jumlah, lalu klik **Tambah**.
        2. Buka halaman **Keranjang** untuk memeriksa pesanan, mengubah jumlah item, mengisi data pemesan, dan klik **Konfirmasi & Pesan Sekarang**.
        3. Cek status pesanan (**Diproses** / **Selesai**) beserta rincian struk di halaman **Riwayat Pesanan**.
        """
    )

st.subheader("Akses Cepat")
nav1, nav2, nav3 = st.columns(3)
with nav1:
    st.page_link(
        "Menu_Pemesanan.py",
        label="Mulai Pesan",
        icon=":material/restaurant_menu:",
        use_container_width=True,
    )
with nav2:
    st.page_link(
        "Keranjang_Checkout.py",
        label="Lihat Keranjang",
        icon=":material/shopping_cart:",
        use_container_width=True,
    )
with nav3:
    st.page_link(
        "Riwayat_pesanan.py",
        label="Riwayat Pesanan",
        icon=":material/receipt_long:",
        use_container_width=True,
    )
