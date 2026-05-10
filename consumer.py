import streamlit as st
import pandas as pd
import plotly.express as px

st.title("Consumer Behavior Analysis: Shopping Habits Dashboard")

df = pd.read_csv("shopping_trends.csv")

st.sidebar.header("Filter Dashboard")

Category = st.sidebar.multiselect("Pilih Category",
                                 df['Category'].dropna().unique())  

Seasons = st.sidebar.multiselect("Pilih Season",
                                 df['Season'].dropna().unique())  

Genders = st.sidebar.multiselect("Pilih Gender",
                                 df['Gender'].dropna().unique())    


st.sidebar.subheader("Filter Rentang Usia")
min_usia, max_usia = int(df['Age'].min()),int(df['Age'].max())
usia_range = st.sidebar.slider("Usia", min_value=min_usia, max_value=max_usia,
                               value = (min_usia,max_usia))

df_selection = df[
    (df["Category"].isin(Category))&
    (df["Season"].isin(Seasons))&
    (df["Gender"].isin(Genders))&
    (df["Age"].between(usia_range[0],usia_range[1]))
]

st.subheader("Data Table")
st.dataframe(df_selection)

st.subheader("🛍️ Shopping Habits Analysis")
total_revenue = df_selection["Purchase Amount (USD)"].sum()
total_customers = df_selection.shape[0]
avg_rating = df_selection["Review Rating"].mean()
avg_purchase = df_selection["Purchase Amount (USD)"].mean()

col1, col2, col3, col4 = st.columns(4)
with col1:
    st.metric("Total Revenue", f"${total_revenue:,.0f}")
with col2:
    st.metric("Total Sales", f"{total_customers}")
with col3:
    st.metric("Avg. Rating", f"{avg_rating:.1f} ⭐")
with col4:
    st.metric("Avg. Spend", f"${avg_purchase:.1f}")

st.markdown("---")

col_left, col_right = st.columns(2)

with col_left:
    st.subheader("❄️ Tren Penjualan per Musim")
    # Mengurutkan musim agar rapi
    season_order = ['Spring', 'Summer', 'Fall', 'Winter']
    season_data = df_selection.groupby('Season')['Purchase Amount (USD)'].sum().reindex(season_order).reset_index()
    
    fig_season = px.line(
        season_data, x='Season', y='Purchase Amount (USD)',
        markers=True, title="Total Revenue per Musim",
        template='plotly_white'
    )
    st.plotly_chart(fig_season, use_container_width=True)

with col_right:
    st.subheader("📦 Proporsi Kategori")
    fig_cat = px.pie(
        df_selection, names='Category', 
        hole=0.4, title="Distribusi Kategori Produk",
        color_discrete_sequence=px.colors.qualitative.Safe
    )
    st.plotly_chart(fig_cat, use_container_width=True)

st.markdown("---")


col_a, col_b = st.columns(2)

with col_a:
    st.subheader("💳 Metode Pembayaran Terpopuler")
    pay_data = df_selection['Payment Method'].value_counts().reset_index()
    fig_pay = px.bar(
        pay_data, x='count', y='Payment Method', orientation='h',
        color='Payment Method', title="Frekuensi Penggunaan Metode Pembayaran",
        template='plotly_white'
    )
    st.plotly_chart(fig_pay, use_container_width=True)

with col_b:
    st.subheader("⭐ Distribusi Rating dari Pelanggan")
    fig_rate = px.histogram(
        df_selection, x='Review Rating', nbins=10,
        title="Sebaran Penilaian Pelanggan",
        color_discrete_sequence=['#FFA15A'], template='plotly_white'
    )
    st.plotly_chart(fig_rate, use_container_width=True)

    st.markdown("---")

st.subheader("🎗️ Loyalitas Pelanggan (Subscription)")
fig_sub = px.pie(
    df_selection, 
    names='Subscription Status', 
    hole=0.5,
    color_discrete_sequence=px.colors.qualitative.Pastel,
    template='plotly_white'
)
st.plotly_chart(fig_sub, use_container_width=True)