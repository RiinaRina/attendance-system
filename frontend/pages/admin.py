import streamlit as st
import pandas as pd
from datetime import date

from api import (
    create_lecturer,
    create_class,
    add_student,
    export_attendance,
    get_attendance_summary
)

st.title("👨‍💼 Admin Dashboard")

# ================= AUTH =================
if "token" not in st.session_state or st.session_state.role != "admin":
    st.error("❌ Bạn không có quyền truy cập trang này")
    st.stop()

token = st.session_state.token

# ================== TABS ==================
tab1, tab2, tab3, tab4 = st.tabs([
    "👨‍🏫 Giảng viên",
    "📘 Lớp học",
    "👨‍🎓 Sinh viên",
    "📤 Xuất & Thống kê"
])

# ======================================================
# TAB 1: CREATE LECTURER
# ======================================================
with tab1:
    st.subheader("➕ Tạo tài khoản giảng viên")

    u = st.text_input("Username giảng viên", key="lec_user")
    p = st.text_input("Password giảng viên", type="password", key="lec_pass")

    if st.button("✅ Tạo giảng viên", use_container_width=True):
        res = create_lecturer(token, u, p)

        if res.status_code == 200:
            st.success("🎉 Tạo giảng viên thành công")
        else:
            st.error(res.text)

# ======================================================
# TAB 2: CREATE CLASS
# ======================================================
with tab2:
    st.subheader("📘 Tạo lớp học mới")

    subject_code = st.text_input("Mã môn học", key="subj")
    class_code = st.text_input("Mã lớp", key="class")
    room = st.text_input("Phòng học", key="room")
    time = st.text_input("Thời gian học", key="time")
    lecturer_id = st.text_input("ID giảng viên phụ trách", key="lec_id")

    if st.button("✅ Tạo lớp", use_container_width=True):
        data = {
            "subject_code": subject_code,
            "class_code": class_code,
            "room": room,
            "time": time,
            "lecturer_id": lecturer_id
        }

        res = create_class(token, data)

        if res.status_code == 200:
            st.success("🎉 Tạo lớp thành công")
        else:
            st.error(res.text)

# ======================================================
# TAB 3: ADD STUDENT
# ======================================================
with tab3:
    st.subheader("👨‍🎓 Thêm sinh viên vào hệ thống")

    name = st.text_input("Họ tên sinh viên", key="stu_name")
    sid = st.text_input("MSSV", key="stu_id")

    if st.button("✅ Thêm sinh viên", use_container_width=True):
        res = add_student(token, name, sid)

        if res.status_code == 200:
            st.success("🎉 Thêm sinh viên thành công")
        else:
            st.error(res.text)

# ======================================================
# TAB 4: EXPORT + SUMMARY
# ======================================================
with tab4:
    st.subheader("📤 Xuất dữ liệu điểm danh")

    class_code_export = st.text_input("Mã lớp cần xuất", key="export_class")

    col1, col2 = st.columns(2)
    with col1:
        from_date = st.date_input("Từ ngày", value=date.today(), key="export_from")
    with col2:
        to_date = st.date_input("Đến ngày", value=date.today(), key="export_to")

    if st.button("⬇️ Xuất file CSV", use_container_width=True):
        res = export_attendance(
            token,
            class_code_export,
            from_date.isoformat(),
            to_date.isoformat()
        )

        if res.status_code == 200:
            st.download_button(
                label="📥 Tải file CSV",
                data=res.content,
                file_name=f"attendance_{class_code_export}.csv",
                mime="text/csv",
                use_container_width=True
            )
        else:
            st.error("❌ Xuất dữ liệu thất bại")

    st.divider()

    st.subheader("📊 Thống kê % chuyên cần theo sinh viên")

    class_code_stat = st.text_input("Mã lớp cần thống kê", key="stat_class")

    if st.button("📈 Xem thống kê", use_container_width=True):
        res = get_attendance_summary(token, class_code_stat)

        if res.status_code == 200:
            data = res.json()
            df = pd.DataFrame(data)

            if df.empty:
                st.info("Chưa có dữ liệu thống kê")
            else:
                st.dataframe(df, use_container_width=True)

                st.subheader("📊 Biểu đồ chuyên cần")
                st.bar_chart(
                    df.set_index("student_name")["attendance_percent"]
                )
        else:
            st.error("❌ Không lấy được dữ liệu thống kê")
            st.info("Chưa có dữ liệu thống kê")
            