from datetime import datetime
import streamlit as st

OPSI_MEJA = ["Take Away (Bungkus)", "Meja 1", "Meja 2", "Meja 3", "Meja 4"]


def format_rupiah(angka):
    """Mengubah angka 15000 menjadi format 'Rp 15.000'."""
    return "Rp " + f"{angka:,}".replace(",", ".")


def ubah_jumlah_item(indeks, perubahan):
    """Mengubah jumlah item di keranjang; hapus jika jumlah menjadi 0 atau kurang."""
    if indeks < 0 or indeks >= len(st.session_state.keranjang):
        return

    jumlah_baru = st.session_state.keranjang[indeks]["jumlah"] + perubahan
    if jumlah_baru <= 0:
        st.session_state.keranjang.pop(indeks)
    else:
        st.session_state.keranjang[indeks]["jumlah"] = jumlah_baru


def hapus_item_keranjang(indeks):
    """Menghapus satu item dari keranjang berdasarkan indeks."""
    if indeks >= 0 and indeks < len(st.session_state.keranjang):
        st.session_state.keranjang.pop(indeks)


def kosongkan_keranjang():
    """Mengosongkan seluruh isi keranjang."""
    st.session_state.keranjang = []


st.title("Keranjang Pemesanan")
st.caption("Periksa kembali pesanan Anda sebelum melakukan konfirmasi.")

# Menampilkan pesan sukses setelah checkout berhasil dilakukan
if st.session_state.pesanan_terakhir is not None:
    pesanan = st.session_state.pesanan_terakhir
    with st.container(border=True):
        st.success(
            f"Pesanan atas nama **{pesanan['nama']}** ({pesanan['meja']}) "
            f"sebesar **{format_rupiah(pesanan['total'])}** berhasil dibuat "
            f"dengan status **{pesanan['status']}**."
        )
        st.page_link(
            "Riwayat_pesanan.py",
            label="Lihat Riwayat Pesanan",
            icon=":material/receipt_long:",
        )
    st.session_state.pesanan_terakhir = None

# Kondisi ketika keranjang masih kosong
if len(st.session_state.keranjang) == 0:
    st.info("Keranjang Anda masih kosong. Silakan pilih menu terlebih dahulu.")
    st.page_link(
        "Menu_Pemesanan.py",
        label="Buka Daftar Menu",
        icon=":material/restaurant_menu:",
    )
else:
    total_harga = 0
    total_item = 0

    # Menampilkan daftar item di keranjang
    for indeks, item in enumerate(st.session_state.keranjang):
        subtotal = item["harga"] * item["jumlah"]
        total_harga = total_harga + subtotal
        total_item = total_item + item["jumlah"]

        with st.container(border=True):
            col_info, col_qty, col_sub, col_hapus = st.columns(
                [2.8, 1.8, 1.5, 1.0],
                vertical_alignment="center",
            )

            with col_info:
                st.write(f"**{item['nama']}**")
                st.caption(f"Harga satuan: {format_rupiah(item['harga'])}")

            with col_qty:
                btn_kurang, txt_qty, btn_tambah = st.columns([1, 1, 1], vertical_alignment="center")
                with btn_kurang:
                    st.button(
                        "-",
                        key=f"kurang_{item['id']}_{indeks}",
                        use_container_width=True,
                        on_click=ubah_jumlah_item,
                        args=(indeks, -1),
                    )
                with txt_qty:
                    st.button(
                        str(item["jumlah"]),
                        key=f"jml_{item['id']}_{indeks}",
                        disabled=True,
                        use_container_width=True,
                    )
                with btn_tambah:
                    st.button(
                        "+",
                        key=f"tambah_{item['id']}_{indeks}",
                        use_container_width=True,
                        on_click=ubah_jumlah_item,
                        args=(indeks, 1),
                    )

            with col_sub:
                st.caption("Subtotal")
                st.write(f"**{format_rupiah(subtotal)}**")

            with col_hapus:
                st.button(
                    "Hapus",
                    key=f"hapus_{item['id']}_{indeks}",
                    use_container_width=True,
                    on_click=hapus_item_keranjang,
                    args=(indeks,),
                )

    # Ringkasan total dan tombol kosongkan keranjang
    with st.container(border=True):
        ring1, ring2, ring3 = st.columns([1.5, 2, 1.5], vertical_alignment="center")
        with ring1:
            st.metric("Total Item", f"{total_item} item")
        with ring2:
            st.metric("Total Pembayaran", format_rupiah(total_harga))
        with ring3:
            st.button(
                "Kosongkan Keranjang",
                use_container_width=True,
                on_click=kosongkan_keranjang,
            )

    st.divider()

    # Form data pemesan untuk menyelesaikan checkout
    with st.form("form_checkout"):
        st.subheader("Data Pemesan")
        nama_pemesan = st.text_input("Nama Pemesan", placeholder="Contoh: Budi")
        nomor_meja = st.selectbox("Pilih Nomor Meja", OPSI_MEJA)
        catatan = st.text_area(
            "Catatan Tambahan (Opsional)",
            placeholder="Contoh: Es sedikit, tidak pedas",
        )

        submit = st.form_submit_button(
            "Konfirmasi & Pesan Sekarang",
            type="primary",
            use_container_width=True,
        )

        if submit:
            if not nama_pemesan.strip():
                st.error("Nama pemesan wajib diisi!")
            else:
                # Menyalin daftar item agar data riwayat tidak ikut berubah
                salinan_items = []
                for item_keranjang in st.session_state.keranjang:
                    salinan_items.append({
                        "id": item_keranjang["id"],
                        "nama": item_keranjang["nama"],
                        "harga": item_keranjang["harga"],
                        "jumlah": item_keranjang["jumlah"],
                    })

                catatan_bersih = catatan.strip() if catatan.strip() else "-"
                pesanan_baru = {
                    "waktu": datetime.now().strftime("%d-%m-%Y %H:%M:%S"),
                    "nama": nama_pemesan.strip(),
                    "meja": nomor_meja,
                    "catatan": catatan_bersih,
                    "items": salinan_items,
                    "total": total_harga,
                    "status": "Diproses",
                }

                st.session_state.riwayat.append(pesanan_baru)
                st.session_state.pesanan_terakhir = pesanan_baru
                kosongkan_keranjang()
                st.rerun()
