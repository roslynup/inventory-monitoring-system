import streamlit as st
import pandas as pd
import sqlite3
from db_setup import init_db

# Inisialisasi DB
init_db()

# -----------------------------
# Fungsi Database
# -----------------------------


def fetch_all_records_with_stok():
    con = sqlite3.connect("inventory.db")
    cur = con.cursor()

    query = """
        SELECT 
            sbj.id_barang_jadi,
            sbj.nama_barang_jadi,
            sbj.grade_barang_jadi,
            sbj.satuan_barang_jadi,
            IFNULL(SUM(pjm.jumlah_barang_jadi), 0) AS total_masuk,
            IFNULL(SUM(pjk.jumlah_barang_jadi), 0) AS total_keluar,
            (IFNULL(SUM(pjm.jumlah_barang_jadi), 0) - IFNULL(SUM(pjk.jumlah_barang_jadi), 0)) AS stok
        FROM stok_barang_jadi sbj
        LEFT JOIN produk_jadi_masuk pjm ON sbj.id_barang_jadi = pjm.id_barang_jadi
        LEFT JOIN produk_jadi_keluar pjk ON sbj.id_barang_jadi = pjk.id_barang_jadi
        GROUP BY sbj.id_barang_jadi
        ORDER BY sbj.nama_barang_jadi
    """

    cur.execute(query)
    rows = cur.fetchall()
    con.close()
    return rows


def add_record(data):
    con = sqlite3.connect("inventory.db")
    cur = con.cursor()
    cur.execute(
        'INSERT INTO stok_barang_jadi (nama_barang_jadi, grade_barang_jadi, satuan_barang_jadi) VALUES (?, ?, ?)',
        data
    )
    con.commit()
    con.close()


def update_record(id_barang_jadi, data):
    con = sqlite3.connect("inventory.db")
    cur = con.cursor()
    cur.execute(
        'UPDATE stok_barang_jadi SET nama_barang_jadi = ?, grade_barang_jadi = ?, satuan_barang_jadi = ? WHERE id_barang_jadi = ?',
        (*data, id_barang_jadi)
    )
    con.commit()
    con.close()


def delete_record(id_barang_jadi):
    con = sqlite3.connect("inventory.db")
    cur = con.cursor()
    cur.execute(
        'DELETE FROM stok_barang_jadi WHERE id_barang_jadi = ?', (id_barang_jadi,))
    con.commit()
    con.close()


# -----------------------------
# Session State
# -----------------------------
if "show_add_dialog" not in st.session_state:
    st.session_state.show_add_dialog = False

if "dialog_type" not in st.session_state:
    st.session_state.dialog_type = None

if "active_record" not in st.session_state:
    st.session_state.active_record = None

# -----------------------------
# Streamlit App
# -----------------------------
st.title("📦 Stok Barang Jadi")
tab1, tab2 = st.tabs(["➕ Tambah Data", "📋 Lihat & Kelola Data"])

# -----------------------------
# Tab1: Tambah Data
# -----------------------------
with tab1:
    st.subheader("Tambah Barang Jadi Baru")

    if st.button('➕ Tambah Barang Jadi'):
        st.session_state.show_add_dialog = True

        @st.dialog("Form Tambah Barang Jadi")
        def tambah_dialog():
            nama_barang_jadi = st.text_input("Nama Barang Jadi")
            grade_barang_jadi = st.selectbox(
                "Grade Barang Jadi", ["B1", "B2", "B3", "B4", "B5"])
            satuan_barang_jadi = st.selectbox("Satuan Barang Jadi", ["Slop"])

            if st.button("💾 Simpan Data"):
                if not (nama_barang_jadi and grade_barang_jadi and satuan_barang_jadi):
                    st.warning("Semua kolom harus diisi!")
                else:
                    add_record(
                        (nama_barang_jadi, grade_barang_jadi, satuan_barang_jadi))
                    st.success("✅ Data berhasil disimpan!")
                    st.session_state.show_add_dialog = False
                    st.rerun()

        if st.session_state.show_add_dialog:
            tambah_dialog()

# -----------------------------
# Tab2: Lihat & Kelola Data
# -----------------------------
with tab2:
    st.subheader("Daftar Stok Barang Jadi")
    data = fetch_all_records_with_stok()

    if not data:
        st.info("Belum ada data Barang Jadi.")
    else:
        # Header kolom
        header_cols = st.columns([2, 1, 1, 1, 1])
        header_cols[0].markdown("**Nama Barang Jadi**")
        header_cols[1].markdown("**Grade**")
        header_cols[2].markdown("**Stok**")
        header_cols[3].markdown("**Satuan**")
        header_cols[4].markdown("**Aksi**")

        # Baris data
        for record in data:
            id_barang_jadi, nama, grade, satuan, total_masuk, total_keluar, stok = record
            cols = st.columns([2, 1, 1, 1, 1])
            cols[0].write(nama)
            cols[1].write(grade)
            cols[2].write(stok)
            cols[3].write(satuan)

            # Tombol edit & hapus
            btn_edit, btn_delete = cols[4].columns([1, 1])
            with btn_edit:
                if st.button("✏️", key=f"edit_{id_barang_jadi}", help="Edit"):
                    st.session_state.dialog_type = "edit"
                    st.session_state.active_record = record
            with btn_delete:
                if st.button("🗑️", key=f"delete_{id_barang_jadi}", help="Hapus"):
                    st.session_state.dialog_type = "delete"
                    st.session_state.active_record = record

        # -----------------------------
        # Dialog Universal (Edit / Delete)
        # -----------------------------
        @st.dialog("Form Data Barang Jadi")
        def universal_dialog(record, mode):
            id_barang_jadi, nama, grade, satuan, *_ = record

            if mode == "edit":
                st.subheader("✏️ Edit Data Barang Jadi")
                new_nama = st.text_input("Nama Barang Jadi", value=nama)
                new_grade = st.selectbox("Grade Barang Jadi", ["B1", "B2", "B3", "B4", "B5"], index=[
                                         "B1", "B2", "B3", "B4", "B5"].index(grade))
                new_satuan = st.selectbox("Satuan Barang Jadi", [
                                          "Slop"], index=["Slop"].index(satuan))

                if st.button("💾 Simpan Perubahan"):
                    update_record(id_barang_jadi,
                                  (new_nama, new_grade, new_satuan))
                    st.success("✅ Data berhasil diperbarui!")
                    st.session_state.dialog_type = None
                    st.session_state.active_record = None
                    st.rerun()

            elif mode == "delete":
                st.subheader("⚠️ Konfirmasi Penghapusan")
                st.warning(
                    f"Apakah Anda yakin ingin menghapus **{nama} ({grade}, {satuan})**?")
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("❌ Batal"):
                        st.session_state.dialog_type = None
                        st.session_state.active_record = None
                        st.rerun()
                with col2:
                    if st.button("✅ Hapus"):
                        delete_record(id_barang_jadi)
                        st.success("✅ Data berhasil dihapus!")
                        st.session_state.dialog_type = None
                        st.session_state.active_record = None
                        st.rerun()

        if st.session_state.dialog_type and st.session_state.active_record:
            universal_dialog(st.session_state.active_record,
                             st.session_state.dialog_type)
