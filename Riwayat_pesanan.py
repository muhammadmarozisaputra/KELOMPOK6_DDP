import streamlit as st


def format_rupiah(angka):
    """Mengubah angka 15000 menjadi format 'Rp 15.000'."""
    return "Rp " + f"{angka:,}".replace(",", ".")


def tandai_pesanan_selesai(indeks_asli):
    """Mengubah status pesanan dari Diproses menjadi Selesai."""
    if indeks_asli >= 0 and indeks_asli < len(st.session_state.riwayat):
        st.session_state.riwayat[indeks_asli]["status"] = "Selesai"


def hapus_semua_riwayat():
    """Menghapus seluruh riwayat pesanan pada sesi saat ini."""
    st.session_state.riwayat = []


st.title("Riwayat Pesanan")
st.caption("Daftar transaksi dan status pesanan Anda selama sesi ini.")

if len(st.session_state.riwayat) == 0:
    st.info("Belum ada riwayat pesanan.")
    st.page_link(
        "Menu_Pemesanan.py",
        label="Mulai Pesan Menu",
        icon=":material/restaurant_menu:",
    )
else:
    # Menghitung total seluruh transaksi di riwayat
    total_transaksi = len(st.session_state.riwayat)
    total_belanja = 0
    for data_pesanan in st.session_state.riwayat:
        total_belanja = total_belanja + data_pesanan["total"]

    # Bar ringkasan dan tombol hapus riwayat dengan konfirmasi
    stat1, stat2, stat3 = st.columns([1.4, 2.0, 1.6], vertical_alignment="center")
    with stat1:
        st.metric("Jumlah Pesanan", f"{total_transaksi} transaksi")
    with stat2:
        st.metric("Total Belanja", format_rupiah(total_belanja))
    with stat3:
        with st.popover("Hapus Riwayat", use_container_width=True):
            st.write("Semua riwayat pesanan akan dihapus permanen untuk sesi ini.")
            st.button(
                "Ya, Hapus Semua",
                type="primary",
                use_container_width=True,
                on_click=hapus_semua_riwayat,
            )

    st.write("")

    # Menampilkan pesanan terbaru di urutan paling atas
    for posisi, pesanan in enumerate(reversed(st.session_state.riwayat), 1):
        indeks_asli = total_transaksi - posisi
        nomor_pesanan = indeks_asli + 1
        status_pesanan = pesanan.get("status", "Diproses")

        judul_expander = (
            f"Pesanan #{nomor_pesanan} - {pesanan['nama']} "
            f"({pesanan['waktu']}) | {status_pesanan}"
        )

        with st.expander(judul_expander, expanded=(posisi == 1)):
            atas1, atas2 = st.columns([3, 1.2], vertical_alignment="center")
            with atas1:
                st.write(f"**Lokasi / Meja:** {pesanan['meja']}")
                st.write(f"**Catatan:** {pesanan['catatan']}")
            with atas2:
                if status_pesanan == "Selesai":
                    st.badge("Selesai", icon=":material/check_circle:", color="green")
                else:
                    st.badge("Diproses", icon=":material/schedule:", color="orange")

            st.write("**Detail Item:**")
            for item in pesanan["items"]:
                subtotal_item = item["harga"] * item["jumlah"]
                st.write(
                    f"- {item['nama']} ({item['jumlah']}x @ {format_rupiah(item['harga'])}) "
                    f"= **{format_rupiah(subtotal_item)}**"
                )

            st.divider()

            bawah1, bawah2 = st.columns([2.5, 1.5], vertical_alignment="center")
            with bawah1:
                st.write(f"**Total Dibayar: {format_rupiah(pesanan['total'])}**")
            with bawah2:
                if status_pesanan == "Diproses":
                    st.button(
                        "Tandai Selesai",
                        key=f"selesai_{indeks_asli}",
                        use_container_width=True,
                        on_click=tandai_pesanan_selesai,
                        args=(indeks_asli,),
                    )

    st.write("")
    st.page_link(
        "Menu_Pemesanan.py",
        label="Pesan Menu Lagi",
        icon=":material/restaurant_menu:",
    )
