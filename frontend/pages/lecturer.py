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

# ================== TABS ==================
tab1, tab2, tab3 = st.tabs([
    "📸 Ghi khuôn mặt",
    "📋 Xem điểm danh",
    "📊 Thống kê chuyên cần"
])

# ======================================================
# TAB 1: REGISTER FACE
# ======================================================
with tab1:
    st.markdown("<div class='box'>", unsafe_allow_html=True)

    st.subheader("📸 Ghi khuôn mặt sinh viên")

    student_id = st.text_input("MSSV sinh viên", placeholder="VD: 20225369")
    image = st.camera_input("Chụp khuôn mặt")

    if st.button("✅ Ghi khuôn mặt", use_container_width=True):
        if not student_id:
            st.warning("⚠️ Vui lòng nhập MSSV")
        elif image is None:
            st.warning("⚠️ Vui lòng chụp ảnh")
        else:
            res = register_face(token, student_id, image)

            if res.status_code == 200:
                st.success("🎉 Đã ghi khuôn mặt thành công!")
            else:
                st.error(res.text)

    st.markdown("</div>", unsafe_allow_html=True)

# ======================================================
# TAB 2: VIEW + EXPORT ATTENDANCE
# ======================================================
with tab2:
    st.markdown("<div class='box'>", unsafe_allow_html=True)

    st.subheader("📋 Danh sách điểm danh theo lớp")

    class_code = st.text_input("Mã lớp", placeholder="VD: 123456")

    if st.button("📌 Xem điểm danh", use_container_width=True):
        res = view_attendance(token, class_code)

        if res.status_code == 200:
            data = res.json()
            if data:
                df = pd.DataFrame(data)
                st.dataframe(df, use_container_width=True)
            else:
                st.info("Chưa có dữ liệu điểm danh")
        else:
            st.error(res.text)

    st.divider()

    st.subheader("📤 Xuất dữ liệu điểm danh (CSV)")
    
    class_code_export = st.text_input("Mã lớp cần xuất", key="export_class")

    col1, col2 = st.columns(2)
    with col1:
        from_date = st.date_input("Từ ngày", value=date.today())
    with col2:
        to_date = st.date_input("Đến ngày", value=date.today())

    if st.button("⬇️ Xuất file CSV", use_container_width=True):
        res = export_attendance(
            token,
            class_code_export,
            from_date.isoformat(),
            to_date.isoformat()
        )

        if res.status_code == 200:
            st.download_button(
                "📥 Tải xuống CSV",
                data=res.content,
                file_name=f"attendance_{class_code_export}.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.error("Xuất dữ liệu thất bại")

    st.markdown("</div>", unsafe_allow_html=True)

# ======================================================
# TAB 3: ATTENDANCE SUMMARY + CHARTS
# ======================================================
with tab3:
    st.markdown("<div class='box'>", unsafe_allow_html=True)

    st.subheader("📊 Thống kê % chuyên cần theo sinh viên")

    class_code_stat = st.text_input("Nhập mã lớp cần thống kê", key="stat")

    if st.button("📈 Xem thống kê", use_container_width=True):
        res = get_attendance_summary(token, class_code_stat)

        if res.status_code == 200:
            data = res.json()
            df = pd.DataFrame(data)

            if df.empty:
                st.info("Chưa có dữ liệu thống kê")
            else:
                st.dataframe(df, use_container_width=True)

                # Highlight <80%
                def highlight(row):
                    if row["attendance_percent"] < 80:
                        return ["background-color: #ffcccc"] * len(row)
                    return [""] * len(row)

                st.subheader("🚨 Sinh viên dưới 80% chuyên cần")
                st.dataframe(df.style.apply(highlight, axis=1))

                # Bar chart
                st.subheader("📊 Biểu đồ cột % chuyên cần")

                fig, ax = plt.subplots()
                ax.bar(df["student_name"], df["attendance_percent"])
                ax.axhline(80, linestyle="--", label="Ngưỡng 80%")
                ax.set_ylabel("% chuyên cần")
                plt.xticks(rotation=45)
                ax.legend()

                st.pyplot(fig)

        else:
            st.error("Không lấy được dữ liệu thống kê")

    st.markdown("</div>", unsafe_allow_html=True)