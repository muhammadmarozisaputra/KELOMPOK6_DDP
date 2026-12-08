import streamlit as st


def init_state():
    """Inisialisasi session_state. Aman dipanggil berulang kali."""
    st.session_state.setdefault("keranjang", [])
    st.session_state.setdefault("riwayat", [])
    st.session_state.setdefault("pesanan_terakhir", None)


def format_rupiah(angka):
    """Mengubah angka 15000 menjadi format 'Rp 15.000'."""
    return "Rp " + f"{angka:,}".replace(",", ".")


def hitung_ringkasan_keranjang():
    """Menghitung total item dan total harga di keranjang."""
    total_item = 0
    total_harga = 0
    for item in st.session_state.keranjang:
        total_item = total_item + item["jumlah"]
        total_harga = total_harga + (item["harga"] * item["jumlah"])
    return total_item, total_harga


# Konfigurasi halaman utama (hanya boleh dipanggil satu kali di main.py)
st.set_page_config(
    page_title="Kafe Sederhana",
    page_icon=":material/local_cafe:",
    layout="centered",
)

init_state()

jumlah_item, total_harga = hitung_ringkasan_keranjang()
judul_keranjang = f"Keranjang ({jumlah_item})" if jumlah_item > 0 else "Keranjang"

# Definisi navigasi antar halaman
halaman = st.navigation([
    st.Page("Home.py", title="Beranda", icon=":material/home:", default=True),
    st.Page("Menu_Pemesanan.py", title="Daftar Menu", icon=":material/restaurant_menu:"),
    st.Page("Keranjang_Checkout.py", title=judul_keranjang, icon=":material/shopping_cart:"),
    st.Page("Riwayat_pesanan.py", title="Riwayat Pesanan", icon=":material/receipt_long:"),
])

# Ringkasan singkat di sidebar agar status keranjang selalu terlihat
with st.sidebar:
    st.divider()
    st.caption("Ringkasan Keranjang")
    if jumlah_item > 0:
        st.write(f"**{jumlah_item} item** dipilih")
        st.write(f"Total: **{format_rupiah(total_harga)}**")
    else:
        st.write("Keranjang masih kosong")

halaman.run()
