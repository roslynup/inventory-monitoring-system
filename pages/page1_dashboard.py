import streamlit as st
import sqlite3
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="Dashboard Inventory", layout="wide")

# -----------------------------
# Fungsi ambil data
# -----------------------------


def get_data(query):
    con = sqlite3.connect("inventory.db")
    df = pd.read_sql_query(query, con)
    con.close()
    return df

# -----------------------------
# Hitung stok bahan baku
# -----------------------------


def get_stok_bahan_baku():
    masuk = get_data("""
        SELECT id_bahan_baku, SUM(jumlah_bahan_baku) as total_masuk
        FROM bahan_baku_masuk GROUP BY id_bahan_baku
    """)
    keluar = get_data("""
        SELECT id_bahan_baku, SUM(jumlah_bahan_baku) as total_keluar
        FROM bahan_baku_keluar GROUP BY id_bahan_baku
    """)
    stok = pd.merge(masuk, keluar, on="id_bahan_baku", how="left").fillna(0)
    stok["stok"] = stok["total_masuk"] - stok["total_keluar"]

    bahan_baku = get_data("SELECT * FROM stok_bahan_baku")
    result = pd.merge(bahan_baku, stok[[
                      "id_bahan_baku", "stok"]], on="id_bahan_baku", how="left").fillna(0)
    return result

# -----------------------------
# Hitung stok barang jadi
# -----------------------------


def get_stok_barang_jadi():
    masuk = get_data("""
        SELECT id_barang_jadi, SUM(jumlah_barang_jadi) as total_masuk
        FROM produk_jadi_masuk GROUP BY id_barang_jadi
    """)
    keluar = get_data("""
        SELECT id_barang_jadi, SUM(jumlah_barang_jadi) as total_keluar
        FROM produk_jadi_keluar GROUP BY id_barang_jadi
    """)
    stok = pd.merge(masuk, keluar, on="id_barang_jadi", how="left").fillna(0)
    stok["stok"] = stok["total_masuk"] - stok["total_keluar"]

    barang_jadi = get_data("SELECT * FROM stok_barang_jadi")
    result = pd.merge(barang_jadi, stok[[
                      "id_barang_jadi", "stok"]], on="id_barang_jadi", how="left").fillna(0)
    return result


# =============================
# DASHBOARD
# =============================

st.title("📊 Dashboard Inventory")

bahan_baku_df = get_stok_bahan_baku()
barang_jadi_df = get_stok_barang_jadi()

# Summary cards
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Jenis Bahan Baku", len(bahan_baku_df))
col2.metric("Total Jenis Barang Jadi", len(barang_jadi_df))
col3.metric("Total Stok Bahan Baku", f"{bahan_baku_df['stok'].sum():,.0f}")
col4.metric("Total Stok Barang Jadi", f"{barang_jadi_df['stok'].sum():,.0f}")

st.markdown("---")

# -----------------------------
# Grafik Stok Bahan Baku
# -----------------------------
st.subheader("📦 Stok Bahan Baku")
fig_baku = px.bar(
    bahan_baku_df,
    x="nama_bahan_baku",
    y="stok",
    text="satuan_bahan_baku",
    color="stok",
    color_continuous_scale="Blues",
    title="Stok Bahan Baku per Jenis"
)
fig_baku.update_layout(xaxis_title="Nama Bahan Baku",
                       yaxis_title="Jumlah Stok", hovermode="x unified")
st.plotly_chart(fig_baku, use_container_width=True)

print(bahan_baku_df)
# -----------------------------
# Grafik Stok Barang Jadi
# -----------------------------
st.subheader("🏭 Stok Barang Jadi")
barang_jadi_df["nama_barang"] = barang_jadi_df["nama_barang_jadi"] + \
    " (" + barang_jadi_df["grade_barang_jadi"] + ")"

fig_jadi = px.bar(
    barang_jadi_df,
    x="nama_barang",
    y="stok",
    text="satuan_barang_jadi",
    color="stok",
    color_continuous_scale="Viridis",
    title="Stok Barang Jadi per Produk"
)
fig_jadi.update_layout(xaxis_title="Nama Barang Jadi",
                       yaxis_title="Jumlah Stok", hovermode="x unified")
st.plotly_chart(fig_jadi, use_container_width=True)
