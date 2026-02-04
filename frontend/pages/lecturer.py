import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import requests
from datetime import date

from api import (
    register_face,
    view_attendance,
    export_attendance,
    get_attendance_summary,
    API_URL
)

# ================== AUTH ==================
st.title("👩‍🏫 GIẢNG VIÊN")

token = st.session_state.get("token")
role = st.session_state.get("role")

if role != "lecturer":
    st.error("❌ Bạn không có quyền truy cập")
    st.stop()

# ================== REGISTER FACE ==================
st.header("📸 Ghi khuôn mặt sinh viên")

student_id = st.text_input("MSSV sinh viên")
image = st.camera_input("Chụp khuôn mặt")

if st.button("Ghi khuôn mặt"):
    if not student_id:
        st.warning("Vui lòng nhập MSSV")
    elif not image:
        st.warning("Vui lòng chụp ảnh")
    else:
        res = register_face(token, student_id, image)
        if res.status_code == 200:
            st.success("✅ Ghi khuôn mặt thành công")
        else:
            st.error(res.text)

st.divider()

# ================== VIEW ATTENDANCE ==================
st.header("📋 Xem danh sách điểm danh")

class_code_view = st.text_input("Mã lớp cần xem")

if st.button("Xem điểm danh"):
    res = view_attendance(token, class_code_view)
    if res.status_code == 200:
        data = res.json()
        if data:
            st.dataframe(pd.DataFrame(data))
        else:
            st.info("Chưa có dữ liệu điểm danh")
    else:
        st.error(res.text)

st.divider()

# ================== EXPORT CSV ==================
st.header("📤 Xuất dữ liệu điểm danh (CSV)")

class_code_export = st.text_input("Mã lớp cần xuất", key="export_class")

col1, col2 = st.columns(2)
with col1:
    from_date = st.date_input("Từ ngày", value=date.today())
with col2:
    to_date = st.date_input("Đến ngày", value=date.today())

if st.button("⬇️ Xuất CSV"):
    if not class_code_export:
        st.warning("Vui lòng nhập mã lớp")
    else:
        res = export_attendance(
            token,
            class_code_export,
            from_date.isoformat(),
            to_date.isoformat()
        )
        if res.status_code == 200:
            st.download_button(
                "📥 Tải file CSV",
                data=res.content,
                file_name=f"attendance_{class_code_export}.csv",
                mime="text/csv"
            )
        else:
            st.error("Xuất dữ liệu thất bại")

st.divider()

# ================== ATTENDANCE SUMMARY ==================
st.header("📊 Thống kê % chuyên cần theo sinh viên")

class_code_stat = st.text_input("Mã lớp cần thống kê", key="stat_class")

if st.button("📈 Xem thống kê"):
    res = get_attendance_summary(token, class_code_stat)

    if res.status_code != 200:
        st.error("Không lấy được dữ liệu thống kê")
        st.stop()

    data = res.json()
    if not data:
        st.warning("Chưa có dữ liệu thống kê")
        st.stop()

    df = pd.DataFrame(data)

    # ---------- TABLE + HIGHLIGHT ----------
    st.subheader("📋 Bảng chuyên cần sinh viên")

    def highlight(row):
        return [
            "background-color: #ffcccc" if row.attendance_percent < 80 else ""
            for _ in row
        ]

    st.dataframe(df.style.apply(highlight, axis=1))

    # ---------- BAR CHART ----------
    st.subheader("📈 % chuyên cần theo sinh viên")

    fig, ax = plt.subplots()
    ax.bar(df["student_name"], df["attendance_percent"])
    ax.axhline(80, color="red", linestyle="--", label="Ngưỡng 80%")
    ax.set_ylabel("% chuyên cần")
    ax.legend()
    plt.xticks(rotation=45)

    st.pyplot(fig)

    # ---------- PIE CHART ----------
    st.subheader("🥧 Tỷ lệ đi học / vắng")

    present = df["present"].sum()
    total = df["total_sessions"].iloc[0] * len(df)
    absent = total - present

    fig2, ax2 = plt.subplots()
    ax2.pie(
        [present, absent],
        labels=["Có mặt", "Vắng"],
        autopct="%1.1f%%",
        colors=["#4CAF50", "#F44336"]
    )
    st.pyplot(fig2)

    # ---------- EXPORT EXCEL ----------
    st.subheader("📤 Xuất Excel tổng hợp")

    res_excel = requests.get(
        f"{API_URL}/export/summary/excel/{class_code_stat}",
        headers={"Authorization": f"Bearer {token}"}
    )

    if res_excel.status_code == 200:
        st.download_button(
            "⬇️ Tải file Excel",
            data=res_excel.content,
            file_name=f"attendance_summary_{class_code_stat}.xlsx"
        )
    else:
        st.error("Xuất Excel thất bại")
