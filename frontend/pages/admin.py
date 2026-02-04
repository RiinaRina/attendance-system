import streamlit as st
from api import create_lecturer, create_class, add_student, export_attendance
from datetime import date

st.title("👨‍💼 Admin Dashboard")

if "token" not in st.session_state or st.session_state.role != "admin":
    st.error("❌ Bạn không có quyền truy cập trang này")
    st.stop()

token = st.session_state.token

# -------- CREATE LECTURER --------
st.header("➕ Tạo giảng viên")
u = st.text_input("Username giảng viên")
p = st.text_input("Password giảng viên", type="password")

if st.button("Tạo giảng viên"):
    res = create_lecturer(token, u, p)
    if res.status_code == 200:
        st.success("Tạo giảng viên thành công")
    else:
        st.error(res.text)

st.divider()

# -------- CREATE CLASS --------
st.header("📘 Tạo lớp học")
data = {
    "subject_code": st.text_input("Mã môn học"),
    "class_code": st.text_input("Mã lớp"),
    "room": st.text_input("Phòng học"),
    "time": st.text_input("Thời gian học"),
    "lecturer_id": st.text_input("ID giảng viên")
}

if st.button("Tạo lớp"):
    res = create_class(token, data)
    if res.status_code == 200:
        st.success("Tạo lớp thành công")
    else:
        st.error(res.text)

st.divider()

# -------- ADD STUDENT --------
st.header("👨‍🎓 Thêm sinh viên")
name = st.text_input("Họ tên sinh viên")
sid = st.text_input("MSSV")

if st.button("Thêm sinh viên"):
    res = add_student(token, name, sid)
    if res.status_code == 200:
        st.success("Thêm sinh viên thành công")
    else:
        st.error(res.text)

#------- EXPORT ATTENDANCE --------
st.markdown("---")
st.subheader("📤 Xuất dữ liệu điểm danh")

class_code_export = st.text_input("Mã lớp cần xuất", key="export_class")

col1, col2 = st.columns(2)
with col1:
    from_date = st.date_input("Từ ngày", value=date.today(), key="export_from")
with col2:
    to_date = st.date_input("Đến ngày", value=date.today(), key="export_to")

if st.button("⬇️ Xuất file CSV"):
    if not class_code_export:
        st.warning("Vui lòng nhập mã lớp")
    else:
        res = export_attendance(
            st.session_state.token,
            class_code_export,
            from_date.isoformat(),
            to_date.isoformat()
        )

        if res.status_code == 200:
            st.download_button(
                label="📥 Tải file CSV",
                data=res.content,
                file_name=f"attendance_{class_code_export}.csv",
                mime="text/csv"
            )
        else:
            st.error("Xuất dữ liệu thất bại")
            
#------- ATTENDANCE SUMMARY --------
st.markdown("---")
st.subheader("📊 Thống kê % chuyên cần theo sinh viên")

class_code_stat = st.text_input("Mã lớp cần thống kê", key="stat_class")

if st.button("📈 Xem thống kê"):
    res = get_attendance_summary(st.session_state.token, class_code_stat)

    if res.status_code == 200:
        data = res.json()
        df = pd.DataFrame(data)

        st.dataframe(df)

        # Biểu đồ
        st.bar_chart(
            df.set_index("student_name")["percent"]
        )
    else:
        st.error("Không lấy được dữ liệu thống kê")
