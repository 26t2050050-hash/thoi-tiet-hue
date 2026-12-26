
import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(
    page_title="Thời tiết thành phố Huế",
    page_icon="🌦️",
    layout="wide"
)

st.title("🌦️ DASHBOARD THỜI TIẾT THÀNH PHỐ HUẾ")
st.caption("Hệ thống theo dõi và cập nhật dữ liệu thời tiết hằng ngày")

# Đọc dữ liệu trực tiếp từ GitHub
URL = "https://raw.githubusercontent.com/26t2050050-hash/thoi-tiet-hue/main/data/thoi_tiet_hue.csv"

@st.cache_data(ttl=300)
def load_data():
    df = pd.read_csv(URL)
    df["Ngay"] = pd.to_datetime(df["Ngay"])
    return df.sort_values("Ngay")

try:
    df = load_data()

    st.success("Đã kết nối dữ liệu thời tiết từ GitHub!")

    # Các chỉ số tổng quan
    c1, c2, c3 = st.columns(3)

    c1.metric(
        "Nhiệt độ cao nhất",
        f'{df["Nhiet_do_cao_nhat_C"].max():.1f} °C'
    )

    c2.metric(
        "Tổng lượng mưa",
        f'{df["Luong_mua_mm"].sum():.1f} mm'
    )

    c3.metric(
        "Gió mạnh nhất",
        f'{df["Toc_do_gio_max_kmh"].max():.1f} km/h'
    )

    # Biểu đồ nhiệt độ
    st.subheader("1. Biểu đồ nhiệt độ")
    fig1 = px.line(
        df,
        x="Ngay",
        y=["Nhiet_do_cao_nhat_C", "Nhiet_do_thap_nhat_C"],
        markers=True,
        title="Nhiệt độ cao nhất và thấp nhất"
    )
    st.plotly_chart(fig1, use_container_width=True)

    # Biểu đồ lượng mưa
    st.subheader("2. Biểu đồ lượng mưa")
    fig2 = px.bar(
        df,
        x="Ngay",
        y="Luong_mua_mm",
        title="Lượng mưa theo ngày"
    )
    st.plotly_chart(fig2, use_container_width=True)

    # Biểu đồ tốc độ gió
    st.subheader("3. Biểu đồ tốc độ gió")
    fig3 = px.line(
        df,
        x="Ngay",
        y="Toc_do_gio_max_kmh",
        markers=True,
        title="Tốc độ gió tối đa theo ngày"
    )
    st.plotly_chart(fig3, use_container_width=True)

    st.subheader("4. Bảng dữ liệu thời tiết")
    st.dataframe(df, use_container_width=True)

    st.caption("Nguồn dữ liệu: Open-Meteo API. Dữ liệu dự báo.")

except Exception as e:
    st.error(f"Không thể tải dữ liệu: {e}")
