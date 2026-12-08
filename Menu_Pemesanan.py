import streamlit as st

DAFTAR_MENU = [
    {
        "id": 1,
        "nama": "Kopi Susu Gula Aren",
        "harga": 18000,
        "kategori": "Minuman",
        "deskripsi": "Espresso lembut dipadukan susu segar dan manisnya gula aren.",
    },
    {
        "id": 2,
        "nama": "Americano Dingin",
        "harga": 15000,
        "kategori": "Minuman",
        "deskripsi": "Ekstraksi kopi hitam dingin yang ringan dan menyegarkan.",
    },
    {
        "id": 3,
        "nama": "Matcha Latte",
        "harga": 22000,
        "kategori": "Minuman",
        "deskripsi": "Bubuk matcha pilihan berpadu dengan susu hangat atau dingin.",
    },
    {
        "id": 4,
        "nama": "Nasi Goreng Spesial",
        "harga": 28000,
        "kategori": "Makanan",
        "deskripsi": "Nasi goreng bumbu gurih lengkap dengan telur dan pelengkap.",
    },
    {
        "id": 5,
        "nama": "Kentang Goreng",
        "harga": 15000,
        "kategori": "Camilan",
        "deskripsi": "Potongan kentang renyah keemasan yang cocok untuk teman santai.",
    },
    {
        "id": 6,
        "nama": "Roti Bakar Cokelat",
        "harga": 16000,
        "kategori": "Camilan",
        "deskripsi": "Roti panggang hangat dengan olesan cokelat manis yang lumer.",
    },
]

DAFTAR_KATEGORI = ["Semua", "Minuman", "Makanan", "Camilan"]
WARNA_BADGE = ["blue", "gray", "green"]


def format_rupiah(angka):
    """Mengubah angka 15000 menjadi format 'Rp 15.000'."""
    return "Rp " + f"{angka:,}".replace(",", ".")


def ambil_warna_badge(indeks):
    """Mengambil warna badge secara bergantian menggunakan operasi modulus."""
    posisi = indeks % len(WARNA_BADGE)
    return WARNA_BADGE[posisi]


def tambah_ke_keranjang(item, jumlah):
    """Menambah item ke keranjang; jika sudah ada, jumlahnya ditambah."""
    for item_keranjang in st.session_state.keranjang:
        if item_keranjang["id"] == item["id"]:
            item_keranjang["jumlah"] = item_keranjang["jumlah"] + jumlah
            return

    st.session_state.keranjang.append({
        "id": item["id"],
        "nama": item["nama"],
        "harga": item["harga"],
        "jumlah": jumlah,
    })


def aksi_tambah_menu(item_menu, key_jumlah):
    """Callback untuk menambahkan menu ke keranjang saat tombol Tambah ditekan."""
    jumlah_beli = st.session_state[key_jumlah]
    tambah_ke_keranjang(item_menu, jumlah_beli)
    st.toast(
        f"{jumlah_beli}x {item_menu['nama']} ditambahkan ke keranjang.",
        icon=":material/check_circle:",
    )


st.title("Daftar Menu")
st.caption("Pilih makanan dan minuman yang ingin Anda pesan.")

# Menghitung ringkasan keranjang saat ini
jumlah_keranjang = 0
total_keranjang = 0
for item_keranjang in st.session_state.keranjang:
    jumlah_keranjang = jumlah_keranjang + item_keranjang["jumlah"]
    total_keranjang = total_keranjang + (item_keranjang["harga"] * item_keranjang["jumlah"])

with st.container(border=True):
    info_col, link_col = st.columns([3, 1.4], vertical_alignment="center")
    with info_col:
        if jumlah_keranjang > 0:
            st.write(
                f"Keranjang saat ini: **{jumlah_keranjang} item** "
                f"(Total **{format_rupiah(total_keranjang)}**)"
            )
        else:
            st.write("Keranjang Anda masih kosong. Silakan pilih menu di bawah.")
    with link_col:
        st.page_link(
            "Keranjang_Checkout.py",
            label="Lihat Keranjang",
            icon=":material/shopping_cart:",
            use_container_width=True,
        )

# Filter kategori menu
kategori_dipilih = st.segmented_control(
    "Filter Kategori",
    DAFTAR_KATEGORI,
    default="Semua",
)
if not kategori_dipilih:
    kategori_dipilih = "Semua"

st.write("")

# Menyaring menu berdasarkan kategori yang dipilih
menu_ditampilkan = []
for item in DAFTAR_MENU:
    if kategori_dipilih == "Semua" or item["kategori"] == kategori_dipilih:
        menu_ditampilkan.append(item)

# Menampilkan daftar menu dalam kartu bawaan Streamlit
for indeks, item in enumerate(menu_ditampilkan):
    warna_badge = ambil_warna_badge(indeks)
    key_qty = f"qty_{item['id']}"

    with st.container(border=True):
        col1, col2, col3 = st.columns([3.2, 1.1, 1.2], vertical_alignment="center")

        with col1:
            st.badge(item["kategori"], color=warna_badge)
            st.subheader(item["nama"])
            st.caption(item["deskripsi"])
            st.write(f"**{format_rupiah(item['harga'])}**")

        with col2:
            st.number_input(
                "Jumlah",
                min_value=1,
                max_value=20,
                value=1,
                key=key_qty,
            )

        with col3:
            st.write("")
            st.button(
                "Tambah",
                key=f"btn_{item['id']}",
                type="primary",
                use_container_width=True,
                on_click=aksi_tambah_menu,
                args=(item, key_qty),
            )
