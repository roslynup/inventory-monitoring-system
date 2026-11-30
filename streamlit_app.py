import streamlit as st

# --- PAGE SETUP ---
page1_dashboard = st.Page(
    "pages/page1_dashboard.py",
    title="Dashboard",
    icon=":material/bar_chart:",
    default=True,
)

page21_stokbahanbaku = st.Page(
    "pages/page21_stokbahanbaku.py",
    title="Stok Bahan Baku",
    icon=":material/box:",
)

page22_stokbarangjadi = st.Page(
    "pages/page22_stokbarangjadi.py",
    title="Stok Barang Jadi",
    icon=":material/box:",
)

page31_bahanbakumasuk = st.Page(
    "pages/page31_bahanbakumasuk.py",
    title="Bahan Baku Masuk",
    icon=":material/smart_toy:",
)

page32_bahanbakukeluar = st.Page(
    "pages/page32_bahanbakukeluar.py",
    title="Bahan Baku Keluar",
    icon=":material/smart_toy:",
)

page41_produkjadimasuk = st.Page(
    "pages/page41_produkjadimasuk.py",
    title="Produk Jadi Masuk",
    icon=":material/smart_toy:",
)

page42_produkjadikeluar = st.Page(
    "pages/page42_produkjadikeluar.py",
    title="Produk Jadi Keluar",
    icon=":material/smart_toy:",
)

# --- NAVIGATION SETUP [WITHOUT SECTIONS] ---
# pg = st.navigation(pages=[about_page, project_1_page, project_2_page])

# --- NAVIGATION SETUP [WITH SECTIONS]---
pg = st.navigation(
    {
        "Dashboard": [page1_dashboard],
        "Stok": [page21_stokbahanbaku, page22_stokbarangjadi],
        "Bahan Baku": [page31_bahanbakumasuk,page32_bahanbakukeluar],
        "Produk Jadi": [page41_produkjadimasuk,page42_produkjadikeluar],
    }
)

# --- RUN NAVIGATION ---
pg.run()
